"""WeCom transport and per-identity credential caching."""

import asyncio
from concurrent.futures import Future
from copy import copy
from time import time
from typing import TYPE_CHECKING, Any, Callable, Literal, Optional, overload

from ._credentials import TokenManager, credential_key
from .api import WorkAPI
from .core import TokenStore
from .core.operation import CREDENTIAL_FIELDS, TOKEN_PARAMS, Identity
from .core.transport import ClientSession, check_status
from .exceptions import WorkAPIError, WorkNetworkError, WorkSystemError
from .models.media import MediaDownload
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor

if TYPE_CHECKING:
    from ._identity import (
        BotSession,
        HardwareSession,
        ProviderSession,
        SuiteSession,
    )

# Some error codes identify exactly which credential WeCom rejected.
TOKEN_ERRORS = {
    "suite": {40082, 42009},
    "model": {710400, 710401},
    "device": {40106, 42021},
}


class WorkSession(ClientSession):
    """按调用身份管理企业微信凭据和请求.

    Attributes:
        role: 当前客户端身份。
        identity: 当前会话绑定的业务身份。
        default_credential: 原始请求默认使用的凭据种类。
        api_class: 默认请求资源类。
        api_error: 业务拒绝异常。
        network_error: 网络异常。
        response_decoder: 响应体解码器。
        result_processor: 通过协议检查后使用的结果处理器。
        system_codes: 平台系统错误码。
        system_error: 系统级异常类型。
        token_manager: 当前身份所用的令牌管理器。
        token_store: 管理器持有的凭据存储。
    """

    _binding: Identity
    api_class = WorkAPI
    api_error = WorkAPIError
    network_error = WorkNetworkError
    system_error = WorkSystemError
    system_codes = (-1,)

    def __init__(
        self,
        *,
        token_store: Optional[TokenStore] = None,
        token_manager: Optional[TokenManager] = None,
        _parent: Optional["WorkSession"] = None,
        **options,
    ):
        """初始化当前实例的配置和状态.

        Args:
            token_store: 当前身份的凭据存储。
            token_manager: 共享缓存和进行中的取证，与 token_store 互斥。
            _parent: 派生会话所借用的上级会话。
            **options: 连接池、超时、重试和凭据存储等客户端选项。

        Raises:
            ValueError: 重复指定了令牌存储或管理器。
        """
        if _parent is not None:
            if token_manager is not None or token_store is not None:
                raise ValueError("A derived client uses its parent's token manager")
            token_manager = _parent.token_manager
        if token_manager is not None and token_store is not None:
            raise ValueError("Specify either token_manager or token_store")
        super().__init__(_parent=_parent, **options)
        self.token_manager = token_manager or TokenManager(token_store)
        self.token_store = self.token_manager.token_store
        self._refresh_tasks: dict[asyncio.Task, Future] = (
            _parent._refresh_tasks if _parent is not None else {}
        )
        self.response_decoder = ResponseDecoder()
        self.result_processor = ResultProcessor(self.system_error)

    @property
    def identity(self) -> str:
        """取得业务权限对应的身份.

        Returns:
            绑定后的具体权限范围。
        """
        return self._binding.scope

    @property
    def role(self) -> str:
        """取得提供凭据的原始身份.

        Returns:
            应用、套件或硬件的角色。
        """
        return self._binding.role

    @property
    def default_credential(self) -> str:
        """取得扩展路径所需的默认凭据类型.

        Returns:
            当前身份对应的令牌种类。
        """
        return self._binding.credential

    async def aclose(self):
        """关闭自建连接池前等待本会话发起的共享取证完成."""
        # A task may be done before its completion callback publishes the result.
        # Wait for publication, without propagating close cancellation to peers.
        while self._parent is None and self._refresh_tasks:
            if asyncio.current_task() in self._refresh_tasks:
                raise RuntimeError("Cannot close the client during its own refresh")
            pending = tuple(self._refresh_tasks.values())
            if pending:
                await asyncio.wait([asyncio.wrap_future(done) for done in pending])
        await super().aclose()

    @overload
    def _require_role(self, role: Literal["provider"], /) -> "ProviderSession": ...

    @overload
    def _require_role(self, role: Literal["bot"], /) -> "BotSession": ...

    @overload
    def _require_role(self, role: Literal["hardware"], /) -> "HardwareSession": ...

    @overload
    def _require_role(self, role: Literal["third-party"], /) -> "SuiteSession": ...

    @overload
    def _require_role(self, *roles: str) -> "WorkSession": ...

    def _require_role(self, *roles: str) -> "WorkSession":
        """在取证前检查资源支持的身份.

        Args:
            *roles: 可调用该接口的身份。

        Returns:
            通过身份校验的客户端，可调用该身份专用的凭据方法。

        Raises:
            ValueError: 当前客户端身份不在允许范围内。
        """
        if self.role not in roles:
            raise ValueError(f"This WeCom API requires a {' or '.join(roles)} client")
        return self

    def _token_source(self, kind: str) -> tuple[tuple[object, ...], Callable[..., Any]]:
        """选择对应身份的缓存标识及取证方法.

        Args:
            kind: 凭据种类。

        Returns:
            由子类提供的缓存标识及取证方法。

        Raises:
            ValueError: 当前客户端无法提供该凭据。
        """
        raise ValueError(f"{type(self).__name__} cannot supply a {kind} credential")

    def _credential(self, kind):
        """确定本次取证的完整身份范围.

        Args:
            kind: 当前调用的凭据种类。

        Returns:
            身份隔离的缓存键、协议字段名和取证函数。
        """
        identity, fetch = self._token_source(kind)
        role = self.identity
        if kind == "suite":
            role = "suite"
        elif kind == "model":
            role = "hardware"
        elif self.default_credential == "downstream":
            kind = "downstream"
        return credential_key(role, kind, identity), TOKEN_PARAMS[kind], fetch

    def _token_record(self, kind):
        """获取同步调用的凭据记录.

        Args:
            kind: 凭据种类。

        Returns:
            缓存键、完整记录与可供调用的令牌。
        """
        self._ensure_open()
        return self.token_manager._get(*self._credential(kind), time)

    async def _atoken_record(self, kind):
        """获取异步调用的凭据记录.

        Args:
            kind: 凭据种类。

        Returns:
            缓存键、完整记录与可供调用的令牌。
        """
        self._ensure_open()
        # 只有派生会话借用连接。让本轮取证独立持有其开放状态，仍共享
        # 父级连接、任务表和缓存，首个调用者退出不影响其余等待者。
        source = copy(self) if self._parent is not None else self
        return await self.token_manager._aget(
            *source._credential(kind), time, self._refresh_tasks
        )

    def _discard_token(self, key, rejected):
        """仅清除与被拒记录一致的缓存项.

        Args:
            key: 记录键。
            rejected: 被拒绝的旧记录。
        """
        self.token_manager._discard(key, rejected)

    async def _areject(self, exc, kind, record):
        """在线程中处理外部存储的拒绝通知.

        Args:
            exc: 本次失败的异常。
            kind: 凭据种类。
            record: 本次使用的凭据记录。
        """
        await self.token_manager._store_call(self._reject, exc, kind, record)

    def _prepare_request(
        self,
        api,
        method,
        path,
        options,
        allow_retry,
        credential,
        token_param,
        unsupported,
    ):
        """校验角色与查询参数并确定取证策略.

        Args:
            api: 声明请求域名的资源类。
            method: HTTP 动词。
            path: 以单个斜线开头的相对路径。
            options: 传输层选项与调用参数。
            allow_retry: 当前操作是否允许重放。
            credential: 本次操作声明的凭据种类。
            token_param: 凭据对应的查询参数名。
            unsupported: 禁止调用的身份。

        Returns:
            请求地址、凭据种类、查询参数和令牌字段名。
        """
        from ._generated.routes import ROUTES

        self._ensure_open()
        url = (api or self.api_class)._url(path)
        if (url.scheme, url.host, url.port) != ("https", "qyapi.weixin.qq.com", None):
            raise ValueError("Unexpected WeCom request origin")
        if options.pop("follow_redirects", False):
            raise ValueError("WeCom API requests cannot follow redirects")
        dedicated = options.pop("dedicated", False)
        identities = options.pop("identities", ())
        operation = ROUTES.get(path)
        name = token_param or (TOKEN_PARAMS[credential] if credential else None)
        if operation is not None:
            operation.check(method, self.identity)
            if (
                api is None
                or credential != operation.credential
                or name != operation.token_param
                or allow_retry != operation.retry
                or (dedicated and not operation.dedicated)
            ):
                raise ValueError("Inconsistent WeCom operation policy")
        if (
            identities
            and self.identity not in identities
            or self.identity in unsupported
            or self.role in unsupported
        ):
            raise ValueError("This client cannot use the requested operation")
        query = {
            k: v for k, v in (options.get("params") or {}).items() if v is not None
        }
        supplied = CREDENTIAL_FIELDS.intersection(query)
        if supplied and (credential or (name is not None and supplied != {name})):
            raise ValueError("Configure credentials on the WeCom client")
        return url, credential, url.params.merge(query), name if credential else None

    def request(
        self,
        method,
        path,
        *,
        api=None,
        credential=None,
        token_param=None,
        unsupported=(),
        allow_retry=False,
        allow_binary=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        """Send a synchronous request to a relative WeCom path.

        Args:
            method: HTTP 动词。
            path: 以单个斜线开头的相对路径。
            api: 声明请求域名的资源类。
            credential: 本次操作声明的凭据种类。
            token_param: 凭据对应的查询参数名。
            unsupported: 禁止调用的身份。
            allow_retry: 当前操作是否允许安全重试。
            allow_binary: 是否允许二进制文件响应。
            response_decoder: 响应体解码器。
            result_processor: 通过协议检查后使用的结果处理器。
            **options: 传输层选项与调用参数。

        Returns:
            校验后的原始数据或结果处理器生成的对象。
        """
        url, kind, params, name = self._prepare_request(
            api,
            method,
            path,
            options,
            allow_retry,
            credential,
            token_param,
            unsupported,
        )
        record = self._token_record(kind) if name is not None else None
        options["params"] = (
            params.set(name, record[2]) if name is not None and record else params
        )
        try:
            res = self._send(method, url, allow_retry=allow_retry, **options)
            data = self._parse(res, response_decoder, allow_binary)
        except WorkAPIError as exc:
            self._reject(exc, kind, record)
            raise
        return self._process(method, data, result_processor)

    async def arequest(
        self,
        method,
        path,
        *,
        api=None,
        credential=None,
        token_param=None,
        unsupported=(),
        allow_retry=False,
        allow_binary=False,
        response_decoder=None,
        result_processor=None,
        **options,
    ):
        """Send an asynchronous request to a relative WeCom path.

        Args:
            method: HTTP 动词。
            path: 以单个斜线开头的相对路径。
            api: 声明请求域名的资源类。
            credential: 本次操作声明的凭据种类。
            token_param: 凭据对应的查询参数名。
            unsupported: 禁止调用的身份。
            allow_retry: 当前操作是否允许安全重试。
            allow_binary: 是否允许二进制文件响应。
            response_decoder: 响应体解码器。
            result_processor: 通过协议检查后使用的结果处理器。
            **options: 传输层选项与调用参数。

        Returns:
            校验后的原始数据或结果处理器生成的对象。
        """
        url, kind, params, name = self._prepare_request(
            api,
            method,
            path,
            options,
            allow_retry,
            credential,
            token_param,
            unsupported,
        )
        record = await self._atoken_record(kind) if name is not None else None
        options["params"] = (
            params.set(name, record[2]) if name is not None and record else params
        )
        try:
            res = await self._asend(method, url, allow_retry=allow_retry, **options)
            data = self._parse(res, response_decoder, allow_binary)
        except WorkAPIError as exc:
            await self._areject(exc, kind, record)
            raise
        return self._process(method, data, result_processor)

    def _reject(self, exc, kind, record):
        """按错误码和令牌类型处理凭据失效.

        Args:
            exc: 本次失败的异常。
            kind: 凭据种类。
            record: 本次使用的缓存记录。
        """
        if record and (
            exc.code in (40001, 40014, 42001) or exc.code in TOKEN_ERRORS.get(kind, ())
        ):
            try:
                self._discard_token(record[0], record[1])
            except WorkSystemError:
                # 不把存储故障附到对外异常链上，保留实际的业务拒绝。
                exc.credential_discard_failed = True

    @staticmethod
    def _process(method, data, result_processor):
        """仅在协议校验通过后解析一次结果.

        Args:
            method: HTTP 动词。
            data: 已通过协议及状态码检查的内容。
            result_processor: 当前资源指定的解析函数。

        Returns:
            解析结果，未指定处理器时返回原始内容。

        Raises:
            ValueError: 响应字段不符合模型，写操作可能已经执行。
        """
        if result_processor is None:
            return data
        try:
            return result_processor(data)
        except ValueError as exc:
            note = getattr(exc, "add_note", None)
            if method == "POST" and note is not None:
                note("The request was sent. Verify the outcome before repeating it.")
            raise

    def _parse(self, response, response_decoder, allow_binary):
        """解码响应并检查业务码和 HTTP 状态.

        Args:
            response: HTTPX 响应。
            response_decoder: 响应体解码器。
            allow_binary: 是否允许二进制文件响应。

        Returns:
            通过校验和结果处理后的业务数据。
        """
        decoder = response_decoder or (
            self.response_decoder.download
            if allow_binary
            else self.response_decoder.json
        )
        try:
            data = decoder(response)
        except ValueError:
            data = None
        check_status(data, response.status_code)
        if isinstance(data, dict) or (
            (allow_binary or response_decoder is not None)
            and isinstance(data, (bytes, MediaDownload))
        ):
            return data
        raise WorkSystemError(
            "Invalid WeCom response", status_code=response.status_code
        )
