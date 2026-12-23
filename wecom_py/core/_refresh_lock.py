"""Coordinate token refreshes across threads and event loops sharing a client."""

import asyncio
from concurrent.futures import Future
from threading import Lock
from typing import Optional


class RefreshLock:
    """在线程与事件循环之间协调同一凭据的刷新."""

    def __init__(self):
        """初始化当前实例的配置和状态."""
        self._guard = Lock()
        self._owner: Optional[Future] = None

    def _acquire_or_wait(self):
        """尝试获得刷新权或等待当前持有者.

        Returns:
            已获取锁时返回 None，否则返回待完成的 Future。
        """
        with self._guard:
            if self._owner is None:
                self._owner = Future()
                return None
            return self._owner

    def __enter__(self):
        """进入同步上下文."""
        while (owner := self._acquire_or_wait()) is not None:
            owner.result()

    async def __aenter__(self):
        """进入异步上下文."""
        while (owner := self._acquire_or_wait()) is not None:
            await asyncio.shield(asyncio.wrap_future(owner))

    def __exit__(self, *args):
        """释放同步上下文持有的资源.

        Args:
            *args: 上下文退出时的异常信息。
        """
        with self._guard:
            owner, self._owner = self._owner, None
        assert owner is not None
        owner.set_result(None)

    async def __aexit__(self, *args):
        """释放异步上下文持有的资源.

        Args:
            *args: 上下文退出时的异常信息。
        """
        self.__exit__(*args)
