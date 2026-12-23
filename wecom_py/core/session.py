"""Pluggable storage for access tokens and tickets."""

import heapq
from math import isfinite
from threading import Lock
from time import time
from typing import (
    Dict,
    Optional,
    Protocol,
    runtime_checkable,
)


@runtime_checkable
class TokenStore(Protocol):
    """Credential stores implement get and set and control expiry and persistence."""

    def get(self, key: str) -> Optional[str]:
        """Return a stored value or None.

        Args:
            key: 记录键。

        Returns:
            存储值，未命中或已过期时返回 None。
        """
        ...

    def set(self, key: str, value: str) -> None:
        """Save a value.

        Args:
            key: 记录键。
            value: 待处理的值。
        """
        ...


class MemoryTokenStore:
    """Thread-safe process-local storage with optional per-key expiration."""

    def __init__(self) -> None:
        """初始化当前实例的配置和状态."""
        self._values: Dict[str, str] = {}
        self._deadlines: dict[str, float] = {}
        self._expirations: list[tuple[float, str]] = []
        self._lock = Lock()

    def _expire(self) -> None:
        """淘汰已到期且未被续期的记录."""
        if not self._expirations:
            return
        now = time()
        while self._expirations and self._expirations[0][0] <= now:
            deadline, key = heapq.heappop(self._expirations)
            if self._deadlines.get(key) == deadline:
                del self._values[key], self._deadlines[key]

    def get(self, key: str) -> Optional[str]:
        """读取尚未过期的记录.

        Args:
            key: 记录键。

        Returns:
            存储值，未命中或已过期时返回 None。
        """
        with self._lock:
            self._expire()
            return self._values.get(key)

    def set(self, key: str, value: str) -> None:
        """写入无固定到期时间的记录.

        Args:
            key: 记录键。
            value: 待处理的值。
        """
        with self._lock:
            self._expire()
            self._deadlines.pop(key, None)
            self._values[key] = value

    def set_with_expiry(self, key: str, value: str, expires_at: float) -> None:
        """Store a value until the given Unix timestamp.

        Args:
            key: 记录键。
            value: 待处理的值。
            expires_at: 失效时刻的 Unix 时间戳。
        """
        if not isfinite(expires_at):
            raise ValueError("expires_at must be a finite Unix timestamp")
        with self._lock:
            self._values[key] = value
            self._deadlines[key] = expires_at
            heapq.heappush(self._expirations, (expires_at, key))
            self._expire()

    def discard_if_equal(self, key: str, value: str) -> None:
        """Remove the rejected credential only if it is still current.

        Args:
            key: 记录键。
            value: 待处理的值。
        """
        with self._lock:
            if self._values.get(key) == value:
                del self._values[key]
                self._deadlines.pop(key, None)
