"""WeCom transport and per-identity credential caching."""

import hashlib
import json
from contextlib import contextmanager
from threading import RLock
from time import time
from typing import TYPE_CHECKING, Any, Callable, Literal, Optional, cast, overload

from pydantic import ValidationError

from .api import WorkAPI
from .core import TokenStore
from .core._refresh_lock import RefreshLock
from .core.transport import ClientSession, check_status
from .exceptions import WorkAPIError, WorkNetworkError, WorkSystemError
from .models.media.media import MediaDownload
from .response_decoder import ResponseDecoder
from .result_processor import ResultProcessor

if TYPE_CHECKING:
    from .client import (
        BotClient,
        Client,
        HardwareClient,
        ProviderClient,
        ThirdPartyClient,
    )

TOKEN_PARAMS = {
    "corp": "access_token",
    "suite": "suite_access_token",
    "provider": "provider_access_token",
    "bot": "access_token",
    "model": "model_access_token",
    "device": "device_access_token",
    "downstream": "access_token",
}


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
        default_credential: 原始请求默认使用的凭据种类。
        api_class: 默认请求资源类。
        api_error: 业务拒绝异常。
        network_error: 网络异常。
        response_decoder: 响应体解码器。
        result_processor: 通过协议检查后使用的结果处理器。
        system_codes: 平台系统错误码。
        system_error: 系统级异常类型。
    """

    role: str
    default_credential: str
    api_class = WorkAPI
    api_error = WorkAPIError
    network_error = WorkNetworkError
    system_error = WorkSystemError
    system_codes = (-1,)

    def __init__(self, *, token_store: Optional[TokenStore] = None, **options):
        """初始化当前实例的配置和状态.

        Args:
            token_store: 当前身份的凭据存储。
            **options: 连接池、超时、重试和凭据存储等客户端选项。
        """
        super().__init__(token_store=token_store, **options)
        self.response_decoder = ResponseDecoder()
        self.result_processor = ResultProcessor(self.system_error)
        self._token_lock = RLock()
        self._refresh_locks = {kind: RefreshLock() for kind in TOKEN_PARAMS}

    @overload
    def _require_role(self, role: Literal["provider"], /) -> "ProviderClient": ...

    @overload
    def _require_role(self, role: Literal["bot"], /) -> "BotClient": ...

    @overload
    def _require_role(self, role: Literal["hardware"], /) -> "HardwareClient": ...

    @overload
    def _require_role(self, role: Literal["third-party"], /) -> "ThirdPartyClient": ...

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

    def _lookup_token(self, kind):
        """查找仍在有效期内的令牌.

        Args:
            kind: 凭据种类。

        Returns:
            缓存键、可用记录及必要时调用的取证函数。
        """
        if self.role in ("self-built", "customized") and (
            kind == "corp"
            or (
                kind == "downstream"
                and not cast("Client", self).app_id
                and not cast("Client", self).secret_id
            )
        ):
            external = self.token_store.get("access_token")
            if external:
                return "access_token", (external, external), None
        identity, fetch = self._token_source(kind)
        digest = hashlib.sha256(json.dumps(identity).encode()).hexdigest()
        key = f"wecom_py:{self.role}:{kind}:{digest}"
        record = self.token_store.get(key)
        if record:
            cached = json.loads(record)
            if time() < cached["refresh_at"]:
                return key, (record, cached["token"]), None
        return key, None, fetch

    @contextmanager
    def _token_errors(self):
        """将不合法的取证响应转换为系统异常.

        Yields:
            受保护的取证操作区间。
        """
        try:
            yield
        except ValidationError:
            raise self.system_error("Invalid WeCom credential response") from None

    def _save_token(self, kind, key, result):
        """保存令牌并计算提前刷新时刻.

        Args:
            kind: 凭据种类。
            key: 记录键。
            result: 通过校验的凭据响应。

        Returns:
            缓存键、完整记录与可供调用的令牌。
        """
        token = getattr(result, TOKEN_PARAMS[kind])
        ttl = result.expires_in
        record = json.dumps(
            {"token": token, "refresh_at": time() + ttl - min(60, ttl / 10)}
        )
        with self._token_lock:
            self.token_store.set(key, record)
        return key, record, token

    def _token_record(self, kind):
        """在刷新锁内查找或获取凭据.

        Args:
            kind: 凭据种类。

        Returns:
            缓存键、完整记录与可供调用的令牌。
        """
        self._ensure_open()
        with self._refresh_locks[kind]:
            key, cached, fetch = self._lookup_token(kind)
            if cached is not None:
                return key, *cached
            assert fetch is not None
            with self._token_errors():
                return self._save_token(kind, key, fetch())

    async def _atoken_record(self, kind):
        """在刷新锁内异步查找或获取凭据.

        Args:
            kind: 凭据种类。

        Returns:
            缓存键、完整记录与可供调用的令牌。
        """
        self._ensure_open()
        async with self._refresh_locks[kind]:
            key, cached, fetch = self._lookup_token(kind)
            if cached is not None:
                return key, *cached
            assert fetch is not None
            with self._token_errors():
                return self._save_token(kind, key, await fetch(asynchronous=True))

    def _discard_token(self, key, rejected):
        """仅清除与被拒记录一致的缓存项.

        Args:
            key: 记录键。
            rejected: 被拒绝的旧记录。
        """
        with self._token_lock:
            discard = getattr(self.token_store, "discard_if_equal", None)
            if discard is not None:
                discard(key, rejected)
            elif self.token_store.get(key) == rejected:
                self.token_store.set(key, "")

    def _prepare_request(
        self,
        http_client,
        api,
        path,
        options,
        inject_access_token,
        credential,
        token_param,
        unsupported,
    ):
        """校验角色与查询参数并确定取证策略.

        Args:
            http_client: 调用方管理的同步 HTTPX 客户端。
            api: 声明请求域名的资源类。
            path: 以单个斜线开头的相对路径。
            options: 传输层选项与调用参数。
            inject_access_token: 是否注入当前身份的令牌。
            credential: 本次操作声明的凭据种类。
            token_param: 凭据对应的查询参数名。
            unsupported: 禁止调用的身份。

        Returns:
            请求地址、凭据种类、查询参数和令牌字段名。
        """
        self._ensure_open()
        url = (api or self.api_class)._url(path)
        if (url.scheme, url.host, url.port) != ("https", "qyapi.weixin.qq.com", None):
            raise ValueError("Unexpected WeCom request origin")
        if options.pop("follow_redirects", False):
            raise ValueError("WeCom API requests cannot follow redirects")
        if self.role in unsupported:
            raise ValueError(f"{path} does not support {self.role} applications")
        token_name = None
        raw = credential == "default"
        kind = self.default_credential if raw else credential
        query = options.get("params")
        if not raw:
            # Resource signatures represent omitted optional query fields as None.
            query = {k: v for k, v in (query or {}).items() if v is not None}
            if set(TOKEN_PARAMS.values()).intersection(http_client.params.keys()) or (
                kind and set(TOKEN_PARAMS.values()).intersection(query)
            ):
                raise ValueError(
                    "Configure WeCom credentials on the SDK client, not on the HTTP client"
                )
        params = url.params.merge(query or {})
        if inject_access_token and kind:
            name = token_param or TOKEN_PARAMS[kind]
            supplied = name in params or name in http_client.params
            if supplied and not raw:
                raise ValueError(f"Configure {name} on the WeCom client")
            # Only unconfigured low-level requests may omit the default credential.
            anonymous = (
                raw
                and self.role == "self-built"
                and not cast("Client", self).app_id
                and not self.token_store.get("access_token")
            )
            if not supplied and not anonymous:
                token_name = name
        return url, kind, params, token_name

    def request(
        self,
        method,
        path,
        *,
        api=None,
        inject_access_token=True,
        credential="default",
        token_param=None,
        unsupported=(),
        allow_retry=True,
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
            inject_access_token: 是否注入当前身份的令牌。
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
            self._client,
            api,
            path,
            options,
            inject_access_token,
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
        return result_processor(data) if result_processor is not None else data

    async def arequest(
        self,
        method,
        path,
        *,
        api=None,
        inject_access_token=True,
        credential="default",
        token_param=None,
        unsupported=(),
        allow_retry=True,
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
            inject_access_token: 是否注入当前身份的令牌。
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
            self._async_client,
            api,
            path,
            options,
            inject_access_token,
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
            self._reject(exc, kind, record)
            raise
        return result_processor(data) if result_processor is not None else data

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
            self._discard_token(record[0], record[1])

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
