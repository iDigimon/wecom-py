"""Clients for enterprise applications, third-party suites and service providers."""

import base64
import hashlib
import hmac
import secrets
from time import time
from typing import Callable, Literal, Optional, Union

import httpx

from . import callback as _callback
from ._session import WorkSession
from .callback.tickets import read_ticket
from .core import TokenStore
from .core.models import BinaryFlag
from .core.request import validate_request
from .core.transport import run_sync
from .exceptions import CallbackConfigError
from .models.credentials import (
    BotTokenRequest,
    CorpAuthorizationRequest,
    DeviceTokenRequest,
    ModelTokenRequest,
    SuiteTokenRequest,
)

Ticket = Union[str, Callable[[], str]]


def _current_ticket(ticket: Ticket) -> str:
    """读取最新票据并拒绝空值.

    Args:
        ticket: 票据或返回最新票据的函数。

    Returns:
        当前有效的票据。
    """
    value = ticket() if callable(ticket) else ticket
    if not value:
        raise ValueError("Configure the latest ticket received through the callback")
    return value


class Client(WorkSession):
    """自建应用使用企业 ID 和该应用的 secret 获取企业凭据.

    Attributes:
        app_id: 调用企业的企业 ID。
        default_credential: 低层请求默认使用的凭据种类。
        role: 应用或服务商身份。
        secret_id: 调用身份的密钥，代开发时为永久授权码。
    """

    role = "self-built"
    default_credential = "corp"

    def __init__(
        self,
        *,
        app_id: Optional[str] = None,
        secret_id: Optional[str] = None,
        timeout: float = 10.0,
        http_client: Optional[httpx.Client] = None,
        async_http_client: Optional[httpx.AsyncClient] = None,
        token_store: Optional[TokenStore] = None,
        max_retries: int = 0,
    ) -> None:
        """初始化当前实例的配置和状态.

        Args:
            app_id: 调用企业的企业 ID。
            secret_id: 调用身份的密钥，代开发时为永久授权码。
            timeout: 请求超时秒数。
            http_client: 调用方管理的同步 HTTPX 客户端。
            async_http_client: 调用方管理的异步 HTTPX 客户端。
            token_store: 当前身份的凭据存储。
            max_retries: 可安全重试的请求允许的额外尝试次数。
        """
        self.app_id = app_id
        self.secret_id = secret_id
        super().__init__(
            timeout=timeout,
            http_client=http_client,
            async_http_client=async_http_client,
            token_store=token_store,
            max_retries=max_retries,
        )

    def callback(
        self, *, token: str, encoding_aes_key: str, verify_id: Optional[str] = None
    ) -> "_callback.Callback":
        """为自建或代开发应用创建独立的回调组件.

        Args:
            token: 接收消息页面配置的 Token。
            encoding_aes_key: 接收消息页面配置的加密密钥。
            verify_id: 验证 URL 所需的企业标识，默认同企业 ID。

        Returns:
            绑定当前企业的数据回调组件。

        Raises:
            CallbackConfigError: 未绑定企业、身份不受支持或配置无效。
        """
        if isinstance(self, _DownstreamClient) or not self.app_id:
            raise CallbackConfigError(
                "An explicit enterprise callback identity is required"
            )
        return _callback.Callback.for_corp(
            corp_id=self.app_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            role="customized" if self.role == "customized" else "self-built",
            verify_id=verify_id,
        )

    def _fetch_corp_token(self, *, asynchronous=False):
        """通过对应的企业微信接口换取凭据.

        Args:
            asynchronous: 是否使用异步资源。

        Returns:
            取证响应或异步取证调用。
        """
        if asynchronous:
            from .aio_api.auth import AuthAPI
        else:
            from .api.auth import AuthAPI

        return AuthAPI(self).get_token()

    def _token_source(self, kind):
        """选择对应身份的缓存标识及取证方法.

        Args:
            kind: 凭据种类。

        Returns:
            用于隔离缓存的身份与延迟取证函数。
        """
        if kind == "corp":
            return (
                self._require_credential("app_id"),
                self._require_credential("secret_id"),
            ), self._fetch_corp_token
        if kind == "downstream":
            raise ValueError(
                "Bind the downstream application with for_downstream(corp_id=..., agent_id=...)"
            )
        return super()._token_source(kind)

    def get_access_token(self) -> str:
        """接口英文名：gettoken.

        该接口用于获取当前企业应用的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return self._token_record("corp")[2]

    async def aget_access_token(self) -> str:
        """接口英文名：gettoken.

        该接口用于获取当前企业应用的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return (await self._atoken_record("corp"))[2]

    @validate_request
    def for_downstream(
        self, *, corp_id: str, agent_id: int, business_type: BinaryFlag = 0
    ) -> "Client":
        """绑定一个已授权下级企业的共享应用，按需获取并缓存其凭据.

        派生客户端的凭据独立缓存，连接由上游客户端管理。

        Args:
            corp_id: 目标企业标识。
            agent_id: 目标企业的应用标识。
            business_type: 0 表示企业或局校互联，1 表示上下游。

        Returns:
            绑定目标应用的派生客户端，在上游客户端关闭前使用。
        """
        return _DownstreamClient(self, corp_id, agent_id, business_type)


class _DownstreamClient(Client):
    """在上游连接的有效期内管理单个下游应用.

    Attributes:
        role: 应用或服务商身份。
    """

    def __init__(
        self, upstream: Client, corp_id: str, agent_id: int, business_type: BinaryFlag
    ):
        """初始化当前实例的配置和状态.

        Args:
            upstream: 提供上游凭据和连接的客户端。
            corp_id: 目标企业标识。
            agent_id: 目标企业的应用标识。
            business_type: 0 表示企业或局校互联，1 表示上下游。
        """
        super().__init__(
            app_id=corp_id,
            http_client=upstream._client,
            max_retries=upstream.max_retries,
        )
        self.role = upstream.role
        self._target = (corp_id, agent_id, business_type)
        self._upstream = upstream

    @property
    def _async_client(self):
        """取得供异步调用使用的连接池.

        Returns:
            异步连接池或由工作线程使用的外部同步连接。
        """
        self._ensure_open()
        return self._upstream._async_client

    def _ensure_open(self):
        """检查借用的连接和当前客户端是否有效."""
        super()._ensure_open()
        self._upstream._ensure_open()

    def _fetch_downstream(self, *, asynchronous=False):
        """通过对应的企业微信接口换取凭据.

        Args:
            asynchronous: 是否使用异步资源。

        Returns:
            取证响应或异步取证调用。
        """
        if asynchronous:
            from .aio_api.corp_group.corp import CorpAPI
        else:
            from .api.corp_group.corp import CorpAPI

        corp_id, agent_id, business_type = self._target
        return CorpAPI(self._upstream).get_token(
            corp_id=corp_id, agent_id=agent_id, business_type=business_type
        )

    def _token_source(self, kind):
        """选择对应身份的缓存标识及取证方法.

        Args:
            kind: 凭据种类。

        Returns:
            用于隔离缓存的身份与延迟取证函数。
        """
        if kind == "corp":
            return self._target, self._fetch_downstream
        return super()._token_source(kind)

    def _token_record(self, kind):
        # All enterprise routes on this client share its bound downstream credential.
        """在刷新锁内查找或获取凭据.

        Args:
            kind: 凭据种类。

        Returns:
            缓存键、完整记录与可供调用的令牌。
        """
        return super()._token_record("corp" if kind == "downstream" else kind)

    async def _atoken_record(self, kind):
        # All enterprise routes on this client share its bound downstream credential.
        """在刷新锁内异步查找或获取凭据.

        Args:
            kind: 凭据种类。

        Returns:
            缓存键、完整记录与可供调用的令牌。
        """
        return await super()._atoken_record("corp" if kind == "downstream" else kind)


class CustomizedClient(Client):
    """代开发自建应用使用授权企业 ID 和代开发应用的 permanent_code 作为 secret.

    Attributes:
        role: 应用或服务商身份。
    """

    role = "customized"


class ThirdPartyClient(WorkSession):
    """第三方应用可调用套件接口，并可绑定一家授权企业调用企业接口.

    Attributes:
        auth_corp_id: 授权企业标识。
        default_credential: 低层请求默认使用的凭据种类。
        permanent_code: 企业的永久授权码。
        role: 应用或服务商身份。
        suite_id: 第三方应用的套件标识。
        suite_secret: 套件密钥。
        suite_ticket: 套件票据或读取函数，与 ticket_store 二选一。
        ticket_store: 接收套件推送并为取证提供最新票据的共享后端。
    """

    role = "third-party"
    default_credential = "suite"

    def __init__(
        self,
        *,
        suite_id: str,
        suite_secret: str,
        suite_ticket: Optional[Ticket] = None,
        ticket_store: Optional[_callback.TicketStore] = None,
        auth_corp_id: Optional[str] = None,
        permanent_code: Optional[str] = None,
        **options,
    ):
        """初始化当前实例的配置和状态.

        Args:
            suite_id: 第三方应用的套件标识。
            suite_secret: 套件密钥。
            suite_ticket: 套件票据或读取函数，与 ticket_store 二选一。
            ticket_store: 接收套件推送并为取证提供最新票据的共享后端。
            auth_corp_id: 授权企业标识。
            permanent_code: 企业的永久授权码。
            **options: 连接池、超时、重试和凭据存储等客户端选项。

        Raises:
            CallbackConfigError: suite_ticket 和 ticket_store 同时提供或均未提供。
        """
        self.suite_id = suite_id
        self.suite_secret = suite_secret
        if (suite_ticket is None) == (ticket_store is None):
            raise CallbackConfigError("Provide either suite_ticket or ticket_store")
        self.suite_ticket = suite_ticket
        self.ticket_store = ticket_store
        self.auth_corp_id = auth_corp_id
        self.permanent_code = permanent_code
        super().__init__(**options)

    def callback(
        self,
        *,
        token: str,
        encoding_aes_key: str,
        verify_id: Optional[str] = None,
        personal: bool = False,
    ) -> "_callback.Callback":
        """为已绑定的授权企业创建数据回调组件.

        Args:
            token: 应用回调 Token。
            encoding_aes_key: 应用回调密钥。
            verify_id: 验证地址时使用的服务商企业 ID，默认同授权企业 ID。
            personal: 个人主体的第三方应用设为 True，不与 verify_id 共用。

        Returns:
            按授权企业 ID 验证推送的组件。

        Raises:
            CallbackConfigError: 缺少授权企业 ID 或回调配置错误。
        """
        if not self.auth_corp_id:
            raise CallbackConfigError("Data callbacks require auth_corp_id")
        return _callback.Callback.for_corp(
            corp_id=self.auth_corp_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            role="third-party",
            verify_id=verify_id,
            personal=personal,
        )

    def suite_callback(
        self,
        *,
        token: str,
        encoding_aes_key: str,
        role: Literal["third-party", "customized"] = "third-party",
        verify_id: Optional[str] = None,
        personal: bool = False,
    ) -> "_callback.Callback":
        """创建套件指令回调并复用票据存储.

        Args:
            token: 套件或模板回调 Token。
            encoding_aes_key: 回调密钥。
            role: 代开发模板传 customized，默认第三方。
            verify_id: 验证地址时的接收方标识。
            personal: 个人主体的第三方应用设为 True，不与 verify_id 共用。

        Returns:
            套件或模板指令回调组件。自动写入票据时需配置 ticket_store。

        Raises:
            CallbackConfigError: 回调身份或密钥配置无效。
        """
        return _callback.Callback.for_suite(
            suite_id=self.suite_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            role=role,
            verify_id=verify_id,
            personal=personal,
            ticket_store=self.ticket_store,
        )

    async def _asuite_credentials(self):
        """在线程中读取套件票据，避免阻塞事件循环.

        Returns:
            获取套件令牌的请求参数。

        Raises:
            TicketError: 票据存储不可用或没有有效的套件票据。
        """
        return await run_sync(self._suite_credentials)

    def _suite_credentials(self):
        """按协议组装套件取证参数.

        Returns:
            含最新票据的套件身份参数。

        Raises:
            TicketError: 票据存储不可用或没有有效的套件票据。
        """
        suite_id = self._require_credential("suite_id")
        suite_secret = self._require_credential("suite_secret")
        if self.suite_ticket is not None:
            ticket = _current_ticket(self.suite_ticket)
        elif self.ticket_store is not None:
            ticket = read_ticket(self.ticket_store, "suite_ticket", suite_id)
        else:
            raise CallbackConfigError("Missing ticket source")
        return SuiteTokenRequest(
            suite_id=suite_id,
            suite_secret=suite_secret,
            suite_ticket=ticket,
        ).to_payload()

    def _corp_authorization(self):
        """组装授权企业的永久授权信息.

        Returns:
            授权企业标识及其永久授权码。
        """
        return CorpAuthorizationRequest(
            auth_corp_id=self._require_credential("auth_corp_id"),
            permanent_code=self._require_credential("permanent_code"),
        ).to_payload()

    def _fetch_suite_token(self, *, asynchronous=False):
        """通过对应的企业微信接口换取凭据.

        Args:
            asynchronous: 是否使用异步资源。

        Returns:
            取证响应或异步取证调用。
        """
        if asynchronous:
            from .aio_api.service.auth import AuthAPI
        else:
            from .api.service.auth import AuthAPI

        return AuthAPI(self).get_suite_token()

    def _fetch_corp_token(self, *, asynchronous=False):
        """通过对应的企业微信接口换取凭据.

        Args:
            asynchronous: 是否使用异步资源。

        Returns:
            取证响应或异步取证调用。
        """
        if asynchronous:
            from .aio_api.service.auth import AuthAPI
        else:
            from .api.service.auth import AuthAPI

        return AuthAPI(self).get_corp_token()

    def _token_source(self, kind):
        """选择对应身份的缓存标识及取证方法.

        Args:
            kind: 凭据种类。

        Returns:
            用于隔离缓存的身份与延迟取证函数。
        """
        suite = (self.suite_id, self.suite_secret)
        if kind == "suite":
            return suite, self._fetch_suite_token
        if kind == "corp":
            return (
                *suite,
                *self._corp_authorization().values(),
            ), self._fetch_corp_token
        return super()._token_source(kind)

    def get_access_token(self) -> str:
        """接口英文名：get_corp_token.

        该接口用于获取当前授权企业的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return self._token_record("corp")[2]

    async def aget_access_token(self) -> str:
        """接口英文名：get_corp_token.

        该接口用于获取当前授权企业的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return (await self._atoken_record("corp"))[2]

    def get_suite_access_token(self) -> str:
        """接口英文名：get_suite_token.

        该接口用于获取当前套件或代开发模板的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return self._token_record("suite")[2]

    async def aget_suite_access_token(self) -> str:
        """接口英文名：get_suite_token.

        该接口用于获取当前套件或代开发模板的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return (await self._atoken_record("suite"))[2]


class ProviderClient(WorkSession):
    """服务商凭据用于服务商管理、接口许可和收银台等接口.

    Attributes:
        corp_id: 目标企业标识。
        default_credential: 低层请求默认使用的凭据种类。
        pay_key: 收银台订单签名密钥，发票接口可省略。
        provider_secret: 服务商密钥。
        role: 应用或服务商身份。
    """

    role = "provider"
    default_credential = "provider"

    def __init__(
        self,
        *,
        corp_id: str,
        provider_secret: str,
        pay_key: Optional[str] = None,
        **options,
    ):
        """初始化当前实例的配置和状态.

        Args:
            corp_id: 目标企业标识。
            provider_secret: 服务商密钥。
            pay_key: 收银台订单签名密钥，发票接口可省略。
            **options: 连接池、超时、重试和凭据存储等客户端选项。
        """
        self.corp_id = corp_id
        self.provider_secret = provider_secret
        self.pay_key = pay_key
        super().__init__(**options)

    def _fetch_provider_token(self, *, asynchronous=False):
        """通过对应的企业微信接口换取凭据.

        Args:
            asynchronous: 是否使用异步资源。

        Returns:
            取证响应或异步取证调用。
        """
        if asynchronous:
            from .aio_api.service.auth import AuthAPI
        else:
            from .api.service.auth import AuthAPI

        return AuthAPI(self).get_provider_token()

    def _token_source(self, kind):
        """选择对应身份的缓存标识及取证方法.

        Args:
            kind: 凭据种类。

        Returns:
            用于隔离缓存的身份与延迟取证函数。
        """
        if kind == "provider":
            return (self.corp_id, self.provider_secret), self._fetch_provider_token
        return super()._token_source(kind)

    def _sign_order(self, fields):
        """对协议字段计算服务商订单签名.

        Args:
            fields: 待校验的业务字段。

        Returns:
            补充时间戳、随机串和签名后的业务数据。
        """

        def pairs(data):
            """展开参与订单签名的非空参数.

            Args:
                data: 解码后的业务数据。

            Yields:
                单个签名键值对。
            """
            for key, value in data.items():
                if isinstance(value, dict):
                    yield from pairs(value)
                elif isinstance(value, list):
                    for item in value:
                        yield from pairs({key: item})
                elif value is not None and value != "":
                    if isinstance(value, bool):
                        value = str(value).lower()
                    yield f"{key}={value}"

        if "sig" in fields:
            raise ValueError("The provider client computes the order signature")
        data = dict(fields)
        data.setdefault("ts", int(time()))
        data.setdefault("nonce_str", secrets.token_hex(16))
        canonical = "&".join(sorted(pairs(data))).encode()
        key = self._require_credential("pay_key").encode()
        data["sig"] = base64.b64encode(hmac.digest(key, canonical, "sha256")).decode()
        return data

    def get_provider_access_token(self) -> str:
        """接口英文名：get_provider_token.

        该接口用于获取当前服务商的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return self._token_record("provider")[2]

    async def aget_provider_access_token(self) -> str:
        """接口英文名：get_provider_token.

        该接口用于获取当前服务商的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return (await self._atoken_record("provider"))[2]


class BotClient(WorkSession):
    """智能机器人使用管理后台配置的机器人 ID 和 Secret.

    Attributes:
        bot_id: 智能机器人标识。
        default_credential: 低层请求默认使用的凭据种类。
        role: 应用或服务商身份。
        secret_id: 调用身份的密钥，代开发时为永久授权码。
    """

    role = "bot"
    default_credential = "bot"

    def __init__(self, *, bot_id: str, secret_id: str, **options):
        """初始化当前实例的配置和状态.

        Args:
            bot_id: 智能机器人标识。
            secret_id: 调用身份的密钥，代开发时为永久授权码。
            **options: 连接池、超时、重试和凭据存储等客户端选项。
        """
        self.bot_id = bot_id
        self.secret_id = secret_id
        super().__init__(**options)

    def _bot_signature(self):
        """生成智能机器人取证请求的时间戳、随机串和签名.

        Returns:
            可提交给机器人取证入口的签名参数。
        """
        timestamp = int(time())
        nonce = secrets.token_hex(16)
        secret = self._require_credential("secret_id")
        bot_id = self._require_credential("bot_id")
        signature = hashlib.sha256(
            f"{secret}{bot_id}{timestamp}{nonce}".encode()
        ).hexdigest()
        return BotTokenRequest(
            bot_id=bot_id, time=timestamp, nonce=nonce, signature=signature
        ).to_payload()

    def _fetch_bot_token(self, *, asynchronous=False):
        """通过对应的企业微信接口换取凭据.

        Args:
            asynchronous: 是否使用异步资源。

        Returns:
            取证响应或异步取证调用。
        """
        if asynchronous:
            from .aio_api.ai_bot import AiBotAPI
        else:
            from .api.ai_bot import AiBotAPI

        return AiBotAPI(self).get_token()

    def _token_source(self, kind):
        """选择对应身份的缓存标识及取证方法.

        Args:
            kind: 凭据种类。

        Returns:
            用于隔离缓存的身份与延迟取证函数。
        """
        if kind == "bot":
            return (self.bot_id, self.secret_id), self._fetch_bot_token
        return super()._token_source(kind)


class HardwareClient(WorkSession):
    """硬件服务商按型号取证，也可绑定设备 SN 和设备密钥.

    Attributes:
        default_credential: 低层请求默认使用的凭据种类。
        device_secret: 目标设备密钥。
        device_sn: 目标设备序列号。
        model_id: 硬件型号标识。
        model_secret: 型号密钥。
        model_ticket: 型号票据或读取函数，与 ticket_store 二选一。
        ticket_store: 接收型号推送并为取证提供最新票据的共享后端。
        role: 应用或服务商身份。
    """

    role = "hardware"
    default_credential = "model"

    def __init__(
        self,
        *,
        model_id: str,
        model_secret: str,
        model_ticket: Optional[Ticket] = None,
        ticket_store: Optional[_callback.TicketStore] = None,
        device_sn: Optional[str] = None,
        device_secret: Optional[str] = None,
        **options,
    ):
        """初始化当前实例的配置和状态.

        Args:
            model_id: 硬件型号标识。
            model_secret: 型号密钥。
            model_ticket: 型号票据或读取函数，与 ticket_store 二选一。
            ticket_store: 接收型号推送并为取证提供最新票据的共享后端。
            device_sn: 目标设备序列号。
            device_secret: 目标设备密钥。
            **options: 连接池、超时、重试和凭据存储等客户端选项。

        Raises:
            CallbackConfigError: model_ticket 和 ticket_store 同时提供或均未提供。
        """
        self.model_id = model_id
        self.model_secret = model_secret
        if (model_ticket is None) == (ticket_store is None):
            raise CallbackConfigError("Provide either model_ticket or ticket_store")
        self.model_ticket = model_ticket
        self.ticket_store = ticket_store
        self.device_sn = device_sn
        self.device_secret = device_secret
        super().__init__(**options)

    def callback(
        self, *, token: str, encoding_aes_key: str, model_ack: bytes = b""
    ) -> "_callback.Callback":
        """创建型号票据回调并复用票据存储.

        Args:
            token: 型号回调 Token。
            encoding_aes_key: 型号回调加密密钥。
            model_ack: 写入成功时的 HTTP 响应正文。

        Returns:
            型号回调组件。自动写入票据时需配置 ticket_store。

        Raises:
            CallbackConfigError: 回调身份或密钥配置无效。
        """
        return _callback.Callback.for_model(
            model_id=self.model_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            model_ack=model_ack,
            ticket_store=self.ticket_store,
        )

    async def _amodel_credentials(self):
        """在线程中读取型号票据，避免阻塞事件循环.

        Returns:
            获取型号令牌的请求参数。

        Raises:
            TicketError: 票据存储不可用或没有有效的型号票据。
        """
        return await run_sync(self._model_credentials)

    def _model_credentials(self):
        """组装智能硬件型号凭据.

        Returns:
            含型号标识、密钥和最新票据的协议参数。

        Raises:
            TicketError: 票据存储不可用或没有有效的型号票据。
        """
        model_id = self._require_credential("model_id")
        model_secret = self._require_credential("model_secret")
        if self.model_ticket is not None:
            ticket = _current_ticket(self.model_ticket)
        elif self.ticket_store is not None:
            ticket = read_ticket(self.ticket_store, "model_ticket", model_id)
        else:
            raise CallbackConfigError("Missing ticket source")
        return ModelTokenRequest(
            model_id=model_id,
            model_secret=model_secret,
            model_ticket=ticket,
        ).to_payload()

    def _device_credentials(self):
        """组装绑定设备的凭据.

        Returns:
            设备序列号和设备密钥参数。
        """
        return DeviceTokenRequest(
            device_sn=self._require_credential("device_sn"),
            device_secret=self._require_credential("device_secret"),
        ).to_payload()

    def _fetch_model_token(self, *, asynchronous=False):
        """通过对应的企业微信接口换取凭据.

        Args:
            asynchronous: 是否使用异步资源。

        Returns:
            取证响应或异步取证调用。
        """
        if asynchronous:
            from .aio_api.open_hw.model import ModelAPI
        else:
            from .api.open_hw.model import ModelAPI

        return ModelAPI(self).get_model_token()

    def _fetch_device_token(self, *, asynchronous=False):
        """通过对应的企业微信接口换取凭据.

        Args:
            asynchronous: 是否使用异步资源。

        Returns:
            取证响应或异步取证调用。
        """
        if asynchronous:
            from .aio_api.open_hw.device import DeviceAPI
        else:
            from .api.open_hw.device import DeviceAPI

        return DeviceAPI(self).get_device_token()

    def _token_source(self, kind):
        """选择对应身份的缓存标识及取证方法.

        Args:
            kind: 凭据种类。

        Returns:
            用于隔离缓存的身份与延迟取证函数。
        """
        identity = (self.model_id, self.model_secret)
        if kind == "model":
            return identity, self._fetch_model_token
        if kind == "device":
            return (
                *identity,
                *self._device_credentials().values(),
            ), self._fetch_device_token
        return super()._token_source(kind)
