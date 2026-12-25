"""Manage HTTPX pools, replay policy and transport errors."""

import asyncio
from asyncio import sleep as async_sleep
from collections.abc import AsyncIterable, Iterable, Iterator
from inspect import iscoroutinefunction
from random import uniform
from threading import Lock
from time import sleep

import httpx

from ..exceptions import WorkNetworkError, WorkSystemError
from .operation import check_credential_fields

GATEWAYS = {502, 503, 504}
_INITIAL_RETRY_DELAY = 0.5
_MAX_RETRY_DELAY = 8.0


def _retry_delays() -> Iterator[float]:
    """为单次请求生成带全抖动的指数退避时间.

    Yields:
        每次重试前的等待秒数，在零与当前上限之间均匀采样。
    """
    limit = _INITIAL_RETRY_DELAY
    while True:
        yield uniform(0.0, limit)
        limit = min(limit * 2, _MAX_RETRY_DELAY)


def _transport_error(exc):
    """Classify a send failure without retaining the request URL.

    Args:
        exc: 本次失败的异常。

    Returns:
        不包含请求地址的网络或系统异常。
    """
    transient = (
        httpx.NetworkError,
        httpx.TimeoutException,
        httpx.RemoteProtocolError,
        httpx.ProxyError,
    )
    error = WorkNetworkError if isinstance(exc, transient) else WorkSystemError
    return error(f"WeCom transport failure ({type(exc).__name__})")


async def run_sync(call, *args, **kwargs):
    """Keep a caller's file alive until a cancelled worker stops reading it.

    Args:
        call: 需要在线程中执行的同步操作。
        *args: 传递给底层调用的位置参数。
        **kwargs: 传递给底层调用的关键字参数。

    Returns:
        同步函数的实际返回值。
    """
    task = asyncio.create_task(asyncio.to_thread(call, *args, **kwargs))
    try:
        return await asyncio.shield(task)
    except asyncio.CancelledError:
        await asyncio.gather(task, return_exceptions=True)
        raise


async def _chunks(content):
    """Stream a synchronous multipart iterator without blocking the event loop.

    Args:
        content: 按序提供请求正文的迭代器。

    Yields:
        下一段请求字节。
    """
    end = object()
    iterator = iter(content)
    while (chunk := await run_sync(next, iterator, end)) is not end:
        yield chunk


class ClientSession:
    """Own SDK-created HTTP clients and respect caller-managed lifetimes.

    Attributes:
        http_client: 调用方管理的同步 HTTPX 客户端。
        max_retries: 可安全重试的请求允许的额外尝试次数。
        timeout: 请求超时秒数。
    """

    def __init__(
        self,
        *,
        timeout=10.0,
        max_retries=0,
        http_client=None,
        async_http_client=None,
        _parent=None,
    ):
        """初始化当前实例的配置和状态.

        Args:
            timeout: 请求超时秒数。
            max_retries: 可安全重试的请求允许的额外尝试次数。
            http_client: 调用方管理的同步 HTTPX 客户端。
            async_http_client: 调用方管理的异步 HTTPX 客户端。
            _parent: 借用连接和传输策略的上级会话。
        """
        if type(max_retries) is not int or max_retries < 0:
            raise ValueError("max_retries must be a non-negative integer")
        if _parent is not None:
            _parent._ensure_open()
            if http_client is not None or async_http_client is not None:
                raise ValueError("A derived client borrows its parent's connections")
            timeout, max_retries = _parent.timeout, _parent.max_retries
        self._parent = _parent
        self._pool_lock = Lock()
        self.max_retries = max_retries
        self.timeout = timeout
        self.http_client = http_client
        self._sync_http = http_client
        self._async_http = async_http_client
        self._owned_async = False
        self._closed = False

    def _ensure_open(self):
        """检查会话状态和借用连接随时可能改变的默认查询参数.

        Raises:
            RuntimeError: 当前客户端或其父级已关闭。
            ValueError: 连接池的默认查询参数包含凭据。
        """
        if self._closed:
            raise RuntimeError("Client is closed")
        if self._parent is not None:
            self._parent._ensure_open()
            return
        for pool in (self._sync_http, self._async_http):
            if pool is not None and pool.params:
                check_credential_fields(pool.params)

    @property
    def _client(self):
        """首次同步请求时创建连接池，派生会话借用父级连接.

        Returns:
            当前会话使用的同步 HTTPX 客户端。
        """
        with self._pool_lock:
            self._ensure_open()
            if self._parent is not None:
                return self._parent._client
            if self._sync_http is None:
                self._sync_http = httpx.Client(timeout=self.timeout)
            return self._sync_http

    @property
    def _async_client(self):
        """取得供异步调用使用的连接池.

        Returns:
            异步连接池或由工作线程使用的外部同步连接。
        """
        self._ensure_open()
        if self._parent is not None:
            return self._parent._async_client
        if self._async_http is None:
            if self.http_client is not None:
                return self.http_client
            self._async_http = httpx.AsyncClient(timeout=self.timeout)
            self._owned_async = True
        return self._async_http

    def _require_credential(self, name):
        """读取调用方配置的必需凭据.

        Args:
            name: 字段或凭据名称。

        Returns:
            当前身份持有的非空凭据。
        """
        value = getattr(self, name, None)
        if not value:
            raise ValueError(f"Configure {name} on the client")
        return value

    def __enter__(self):
        """进入同步上下文.

        Returns:
            当前客户端。
        """
        self._ensure_open()
        return self

    def __exit__(self, *args):
        """释放同步上下文持有的资源.

        Args:
            *args: 上下文退出时的异常信息。
        """
        self.close()

    def close(self):
        """Release the owned synchronous pool."""
        with self._pool_lock:
            if self._owned_async:
                raise RuntimeError("Use await client.aclose() to close the async pool")
            if self._closed:
                return
            self._closed = True
        if self.http_client is None and self._sync_http is not None:
            self._sync_http.close()

    async def __aenter__(self):
        """进入异步上下文.

        Returns:
            当前客户端。
        """
        self._ensure_open()
        return self

    async def __aexit__(self, *args):
        """释放异步上下文持有的资源.

        Args:
            *args: 上下文退出时的异常信息。
        """
        await self.aclose()

    async def aclose(self):
        """Close SDK-owned connections in both modes."""
        try:
            if self._owned_async and self._async_http is not None:
                await self._async_http.aclose()
        finally:
            self._owned_async = False
            self.close()

    def _retries(self, method, allow_retry):
        """计算允许的重试次数.

        Args:
            method: HTTP 动词。
            allow_retry: 当前操作是否允许安全重试。

        Returns:
            本次请求允许的额外尝试次数。
        """
        return (
            self.max_retries if allow_retry is True and method.upper() == "GET" else 0
        )

    def _send(self, method, url, *, allow_retry, **options):
        """按重试策略执行同步 HTTP 请求.

        Args:
            method: HTTP 动词。
            url: 已通过校验的请求地址。
            allow_retry: 当前操作是否允许安全重试。
            **options: 传输层选项与调用参数。

        Returns:
            最终的 HTTP 响应。
        """
        retries = self._retries(method, allow_retry)
        delays = _retry_delays()
        for attempt in range(retries + 1):
            client = self._client
            try:
                response = client.request(
                    method, url, follow_redirects=False, **options
                )
            except (httpx.HTTPError, ValueError) as exc:
                error = _transport_error(exc)
            else:
                if response.status_code not in GATEWAYS or attempt == retries:
                    return response
                error = self._gateway_error(response)
            if attempt == retries or not error.retryable:
                raise error
            sleep(next(delays))

    async def _asend(self, method, url, *, allow_retry, **options):
        """按重试策略执行异步 HTTP 请求.

        Args:
            method: HTTP 动词。
            url: 已通过校验的请求地址。
            allow_retry: 当前操作是否允许安全重试。
            **options: 传输层选项与调用参数。

        Returns:
            最终的 HTTP 响应。
        """
        retries = self._retries(method, allow_retry)
        delays = _retry_delays()
        send = self._async_client.request
        native = iscoroutinefunction(send)
        content = options.get("content")
        if (
            native
            and isinstance(content, Iterable)
            and not isinstance(content, (str, bytes, AsyncIterable))
        ):
            options["content"] = _chunks(content)
        for attempt in range(retries + 1):
            if attempt:
                self._ensure_open()
            try:
                if native:
                    response = await send(
                        method, url, follow_redirects=False, **options
                    )
                else:
                    response = await run_sync(
                        send, method, url, follow_redirects=False, **options
                    )
            except (httpx.HTTPError, ValueError) as exc:
                error = _transport_error(exc)
            else:
                if response.status_code not in GATEWAYS or attempt == retries:
                    return response
                error = self._gateway_error(response)
            if attempt == retries or not error.retryable:
                raise error
            await async_sleep(next(delays))

    @staticmethod
    def _gateway_error(response):
        """Avoid replaying a gateway response carrying a business rejection.

        Args:
            response: HTTPX 响应。

        Returns:
            表示网关不可用的网络错误。
        """
        try:
            body = response.json()
        except ValueError:
            body = None
        if isinstance(body, dict) and body.get("errcode") not in (None, 0, "0", ""):
            check_status(body, response.status_code)
        return WorkNetworkError("Gateway failure", status_code=response.status_code)


def check_status(data, status):
    """Raise business errors before evaluating the HTTP status.

    Args:
        data: 解码后的业务数据。
        status: HTTP 状态码。
    """
    from ..exceptions import WorkAPIError

    if isinstance(data, dict):
        code = data.get("errcode")
        if isinstance(code, str):
            code = code.strip() or None
            if code is not None:
                try:
                    code = int(code)
                except ValueError:
                    pass
        if code is not None and (
            isinstance(code, bool) or not isinstance(code, (int, str))
        ):
            raise WorkSystemError("Invalid WeCom error code", status_code=status)
        if code:
            error = WorkSystemError if code == -1 else WorkAPIError
            raise error(str(data.get("errmsg", "")), code=code, status_code=status)
    if not 200 <= status < 300:
        error = WorkNetworkError if status in GATEWAYS else WorkSystemError
        raise error(f"WeCom HTTP status {status}", status_code=status)
