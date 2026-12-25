"""按调用身份隔离凭据存储、刷新与失效通知."""

import asyncio
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager, nullcontext
from contextvars import copy_context
from math import isfinite
from threading import Lock, RLock
from typing import Callable, Optional, TypeVar
from uuid import uuid4
from weakref import WeakValueDictionary

from pydantic import ValidationError

from .core._refresh_lock import RefreshGroup
from .core.session import MemoryTokenStore, TokenStore
from .exceptions import WorkSystemError

# Threads are started only on first use. Synchronous waiters can occupy every
# worker in the caller's default executor while waiting for this very refresh.
_CREDENTIAL_IO = ThreadPoolExecutor(max_workers=4, thread_name_prefix="wecom-token")
_Result = TypeVar("_Result")


async def run_credential_io(operation: Callable[..., _Result], *args) -> _Result:
    """在独立的工作线程中执行同步令牌或票据存储操作.

    Args:
        operation: 需要访问凭据后端的同步函数。
        *args: 传给同步函数的位置参数。

    Returns:
        凭据后端返回的结果。
    """
    loop = asyncio.get_running_loop()
    context = copy_context()
    result = loop.run_in_executor(_CREDENTIAL_IO, lambda: context.run(operation, *args))
    try:
        return await asyncio.shield(result)
    except asyncio.CancelledError:
        await asyncio.gather(result, return_exceptions=True)
        raise


def credential_key(role: str, kind: str, identity: tuple[object, ...]) -> str:
    """生成不含明文标识和凭据的缓存键.

    Args:
        role: 发放此凭据的身份。
        kind: 凭据种类。
        identity: 包含上级身份及对应绑定信息的凭据来源。

    Returns:
        用于存储及合并同一轮取证的键。
    """
    digest = hashlib.sha256(json.dumps(identity).encode()).hexdigest()
    return f"wecom_py:v2:{role}:{kind}:{digest}"


@contextmanager
def _storage_errors():
    """避免向调用者暴露外部存储返回的数据或连接信息.

    Yields:
        受保护的缓存读写操作。
    """
    try:
        yield
    except Exception:
        raise WorkSystemError("WeCom credential store unavailable") from None


class TokenManager:
    """在显式关联的客户端之间共享令牌存储与进行中的取证.

    默认使用进程内存储。多个客户端只有传入同一个管理器才会合并取证。
    跨进程使用外部存储时，应实现原子的 discard_if_equal，确保晚到的
    旧凭据拒绝通知不会删除更新后的记录。

    Attributes:
        token_store: 按身份摘要及凭据种类隔离的存储后端。
    """

    def __init__(self, token_store: Optional[TokenStore] = None) -> None:
        """创建独立的凭据管理器，不创建连接或读取凭据.

        Args:
            token_store: 可选的线程安全存储后端，缺省时使用独立内存存储。
        """
        self._token_store = MemoryTokenStore() if token_store is None else token_store
        self._refresh = RefreshGroup()
        self._guard = Lock()
        self._fallback: WeakValueDictionary = WeakValueDictionary()
        self._discard_if_equal = getattr(self.token_store, "discard_if_equal", None)

    @property
    def token_store(self) -> TokenStore:
        """取得初始化时绑定的存储.

        Returns:
            当前管理器读写并作废凭据的后端。
        """
        return self._token_store

    def _write_lock(self, key):
        """为不支持原子作废的存储按键串行化写入.

        Args:
            key: 当前凭据的缓存键。

        Returns:
            仅保护此键的进程内互斥锁，后端支持原子作废时无需加锁。
        """
        if self._discard_if_equal is not None:
            return nullcontext()
        with self._guard:
            return self._fallback.setdefault(key, RLock())

    def _read(
        self, key: str, clock: Callable[[], float]
    ) -> Optional[tuple[str, str, str]]:
        """读取仍在刷新时刻之前的令牌.

        Args:
            key: 身份对应的缓存键。
            clock: 在存储读取完成后提供 Unix 秒的时钟。

        Returns:
            命中时返回缓存键、记录和令牌，未命中或已过期时返回 None。
        """
        with _storage_errors():
            record = self.token_store.get(key)
            if record:
                cached = json.loads(record)
                refresh_at = cached["refresh_at"]
                if isfinite(refresh_at) and clock() < refresh_at:
                    token = cached["token"]
                    if not isinstance(token, str) or not token.strip():
                        raise ValueError("Invalid cached token")
                    return key, record, token
        return None

    def _write(self, key, field, result, started, clock):
        """保存一次取证的新版本，扣除请求耗时并预留刷新时间.

        Args:
            key: 当前凭据缓存键。
            field: 响应中令牌的协议字段名。
            result: 经模型校验的取证结果。
            started: 发送取证请求前的 Unix 时间，单位为秒。
            clock: 在写入前后提供 Unix 秒的时钟。

        Returns:
            缓存键、带版本的完整记录和令牌。
        """
        token = getattr(result, field)
        ttl = result.expires_in
        try:
            expires = started + ttl
            if not token.strip() or not isfinite(expires) or expires <= clock():
                raise ValueError("Invalid credential")
            record = json.dumps(
                {
                    "token": token,
                    "refresh_at": expires - min(60, ttl / 10),
                    "version": uuid4().hex,
                }
            )
        except (OverflowError, ValueError):
            raise WorkSystemError("Invalid WeCom credential response") from None
        with self._write_lock(key):
            if clock() >= expires:
                raise WorkSystemError("WeCom credential expired before storage")
            with _storage_errors():
                if type(self.token_store) is MemoryTokenStore:
                    self.token_store.set_with_expiry(key, record, expires)
                else:
                    self.token_store.set(key, record)
        if clock() >= expires:
            # 慢写期间可能已有其他调用续期，只作废本次写入的版本。
            self._discard(key, record)
            raise WorkSystemError("WeCom credential expired during storage")
        return key, record, token

    def _discard(self, key, rejected):
        """仅作废被拒版本，兼容只提供 get 和 set 的外部存储.

        Args:
            key: 令牌缓存键。
            rejected: 发送请求时实际使用的完整记录。
        """
        with _storage_errors():
            if self._discard_if_equal is not None:
                self._discard_if_equal(key, rejected)
            else:
                with self._write_lock(key):
                    if self.token_store.get(key) == rejected:
                        self.token_store.set(key, "")
        # 存储的原子作废不能撤回其他线程已经复制、尚未发布的快照。
        self._refresh.reject(key, rejected)

    async def _store_call(self, operation: Callable[..., _Result], *args) -> _Result:
        """在事件循环外访问调用方提供的同步存储.

        Args:
            operation: 访问存储的函数。
            *args: 存储操作参数。

        Returns:
            存储操作的结果。
        """
        if type(self.token_store) is MemoryTokenStore:
            return operation(*args)
        return await run_credential_io(operation, *args)

    def _get(self, key, field, fetch, clock):
        """查找令牌，必要时由一个线程执行取证.

        Args:
            key: 令牌缓存键。
            field: 凭据响应中的令牌字段。
            fetch: 当前身份的取证方法。
            clock: 提供 Unix 秒的时钟。

        Returns:
            本轮有效凭据对应的缓存键、完整记录和令牌。
        """

        def issue(marker):
            """在同一轮中查缓存并按需换取凭据.

            Args:
                marker: 检查缓存快照时使用的轮次标记。

            Returns:
                有效的凭据记录。
            """
            # 作废旧快照时外部存储可能已经续期，重读一次后再决定是否取证。
            for _ in range(2):
                cached = self._read(key, clock)
                if cached is None:
                    break
                if self._refresh.accept_cached(key, marker, cached[1]):
                    return cached
            started = clock()
            try:
                result = fetch()
            except ValidationError:
                raise WorkSystemError("Invalid WeCom credential response") from None
            return self._write(key, field, result, started, clock)

        return self._refresh.call(key, issue)

    async def _aget(self, key, field, fetch, clock, tasks):
        """异步查找令牌，必要时由一个任务执行取证.

        Args:
            key: 令牌缓存键。
            field: 凭据响应中的令牌字段。
            fetch: 当前身份的取证方法。
            clock: 提供 Unix 秒的时钟。
            tasks: 当前会话发起的任务及其跨线程完成通知。

        Returns:
            本轮有效凭据对应的缓存键、完整记录和令牌。
        """

        async def issue(marker, begin_write):
            """在同一轮中异步查缓存并按需换取凭据.

            Args:
                marker: 检查缓存快照时使用的轮次标记。
                begin_write: 确认本轮仍有效并开始提交记录的函数。

            Returns:
                有效的凭据记录。
            """
            # 在事件循环收到结果后检查版本，覆盖工作线程返回前后的作废。
            for _ in range(2):
                cached = await self._store_call(self._read, key, clock)
                if cached is None:
                    break
                if self._refresh.accept_cached(key, marker, cached[1]):
                    return cached
            started = clock()
            try:
                result = await fetch(asynchronous=True)
            except ValidationError:
                raise WorkSystemError("Invalid WeCom credential response") from None
            begin_write()
            return await self._store_call(
                self._write, key, field, result, started, clock
            )

        return await self._refresh.acall(key, issue, tasks)
