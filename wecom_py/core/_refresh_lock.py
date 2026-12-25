"""按凭据键合并线程与事件循环之间同时进行的取证."""

import asyncio
from concurrent.futures import Future
from contextvars import ContextVar
from copy import copy
from threading import Lock, get_ident
from typing import Optional

_REFRESH_STACK: ContextVar[tuple] = ContextVar("wecom_refresh_stack", default=())


class _Flight:
    """保存一轮取证的共享结果及独立于调用者的异步任务.

    Attributes:
        marker: 当前轮次的标记，避免上下文持有任务或令牌。
        owner: 发起取证的线程标识，防止该线程同步等待自己。
        result: 跨线程传递本轮结果或异常的完成通知。
        task: 由事件循环运行的取证任务，同步取证时为空。
        waiters: 正在等待本轮结果的调用者数量。
        writing: 正在提交存储，须等其完成再启动新一轮取证。
        rejected: 本轮执行期间已作废的完整记录，随轮次一起释放。
    """

    def __init__(self):
        """建立本轮独立的完成通知."""
        self.marker = object()
        self.owner = get_ident()
        self.result: Future = Future()
        self.task: Optional[asyncio.Task] = None
        self.waiters = 0
        self.writing = False
        self.rejected: Optional[set[str]] = None


def _unwrap(value):
    """为各调用者单独抛出异常，避免并发修改同一异常的回溯.

    Args:
        value: 完成通知中的凭据记录或失败原因。

    Returns:
        本轮获取的凭据记录。
    """
    if isinstance(value, BaseException):
        try:
            error = copy(value)
        except Exception:
            error = value
        raise error
    return value


class RefreshGroup:
    """允许同一凭据的并发调用共享成功或失败，完成后立即移除."""

    def __init__(self):
        """初始化仅保护索引的互斥锁."""
        self._guard = Lock()
        self._active: dict[str, _Flight] = {}

    def _join(self, key, *, asynchronous):
        """加入正在执行的取证，或成为首个请求者.

        Args:
            key: 完整的身份和凭据种类对应的缓存键。
            asynchronous: 是否通过事件循环等待结果。

        Returns:
            当前轮次及是否需要启动取证。

        Raises:
            RuntimeError: 同步等待会阻塞正在取证的线程。
        """
        with self._guard:
            active = self._active.get(key)
            first = active is None
            if active is None:
                active = self._active[key] = _Flight()
            elif not asynchronous and active.owner == get_ident():
                raise RuntimeError("Cannot wait for a refresh on its own thread")
            elif active.marker in _REFRESH_STACK.get():
                raise RuntimeError("Recursive credential refresh")
            active.waiters += 1
            return active, first

    def reject(self, key: str, record: str) -> None:
        """禁止正在读取同一键的轮次发布已作废的记录.

        Args:
            key: 被拒绝的凭据键。
            record: 含版本号的完整记录，避免误伤同值的新凭据。
        """
        with self._guard:
            active = self._active.get(key)
            if active is not None:
                if active.rejected is None:
                    active.rejected = set()
                active.rejected.add(record)

    def accept_cached(self, key: str, marker: object, record: str) -> bool:
        """检查缓存快照并原子结束命中的读取，防止作废后还有新调用加入.

        Args:
            key: 当前凭据键。
            marker: 发起读取时的轮次标记。
            record: 含版本号的完整快照。

        Returns:
            快照有效时返回 True。已作废时保留本轮等待者，共享后续取证。

        Raises:
            asyncio.CancelledError: 读取期间所有等待者都已退出。
        """
        with self._guard:
            active = self._active.get(key)
            if active is None or active.marker is not marker:
                raise asyncio.CancelledError
            if active.rejected and record in active.rejected:
                return False
            del self._active[key]
            return True

    def _finish(self, key, active, value):
        """移除已完成的轮次，再向所有等待者发布结果.

        Args:
            key: 当前凭据缓存键。
            active: 已结束的取证轮次。
            value: 本轮结果或异常，作为普通值传递给可能已取消的等待者。
        """
        with self._guard:
            if self._active.get(key) is active:
                del self._active[key]
        active.result.set_result(value)

    def call(self, key, issue):
        """在发起线程取证，其他线程等待同一轮结果.

        Args:
            key: 当前凭据缓存键。
            issue: 读取缓存或执行取证的函数。

        Returns:
            当前有效的凭据记录。
        """
        active, first = self._join(key, asynchronous=False)
        if first:
            token = _REFRESH_STACK.set((*_REFRESH_STACK.get(), active.marker))
            try:
                value = issue(active.marker)
            except BaseException as exc:
                self._finish(key, active, exc)
                raise
            finally:
                _REFRESH_STACK.reset(token)
            self._finish(key, active, value)
            return value
        return _unwrap(active.result.result())

    async def acall(self, key, issue, tasks):
        """在独立任务中发起取证，仅当所有调用者退出时取消该任务.

        Args:
            key: 当前凭据缓存键。
            issue: 异步读取缓存或执行取证的函数。
            tasks: 当前会话发起的任务及其跨线程完成通知。

        Returns:
            当前有效的凭据记录。
        """
        active, first = self._join(key, asynchronous=True)
        if first:

            def begin_write():
                """拒绝已无人等待的旧响应，并保护已经开始的存储写入."""
                with self._guard:
                    if self._active.get(key) is not active:
                        raise asyncio.CancelledError
                    active.writing = True

            def finish(task):
                """收取任务结果，即使任务在开始运行前已被取消.

                Args:
                    task: 已完成的独立取证任务。
                """
                try:
                    value = task.result()
                except BaseException as exc:
                    value = exc
                try:
                    self._finish(key, active, value)
                finally:
                    del tasks[task]

            # The task inherits its owner's dependency chain, including when
            # ticket callbacks run in a worker thread.
            token = _REFRESH_STACK.set((*_REFRESH_STACK.get(), active.marker))
            try:
                task = active.task = asyncio.create_task(
                    issue(active.marker, begin_write)
                )
            except BaseException as exc:
                self._finish(key, active, exc)
                raise
            finally:
                _REFRESH_STACK.reset(token)
            tasks[task] = active.result
            task.add_done_callback(finish)
        try:
            return _unwrap(await asyncio.shield(asyncio.wrap_future(active.result)))
        finally:
            with self._guard:
                active.waiters -= 1
                orphan = (
                    not active.waiters
                    and not active.writing
                    and self._active.get(key) is active
                )
                if orphan:
                    del self._active[key]
            if orphan and active.task is not None:
                active.task.get_loop().call_soon_threadsafe(active.task.cancel)
