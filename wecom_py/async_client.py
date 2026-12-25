"""异步客户端、身份工厂及连接生命周期."""

from typing import TYPE_CHECKING, Any, Generic, Mapping, Optional, TypeVar, cast

import httpx
from typing_extensions import Self, Unpack

from . import _identity as identity
from ._base import (
    BaseClient,
    Options,
    as_dict,
    bind_corp,
    bind_device,
    configure,
    require_binding,
)
from .callback import TicketStore
from .core.models import BinaryFlag

if TYPE_CHECKING:
    from ._generated import async_resources as resources
else:
    from ._generated import registry as resources


class AsyncClientOptions(Options, total=False):
    """异步传输配置.

    Attributes:
        http_client: 调用方管理的 HTTPX 异步连接池。
    """

    http_client: Optional[httpx.AsyncClient]


def _options(options: AsyncClientOptions) -> dict[str, Any]:
    """转换异步客户端选项.

    Args:
        options: 异步传输和缓存设置。

    Returns:
        已检查连接模式的参数。
    """
    return configure(httpx.AsyncClient, options)


class _Client(BaseClient):
    """异步 JSON 请求和生命周期管理."""

    _package = "aio_api"

    async def __aenter__(self) -> Self:
        """检查连接状态并进入异步上下文.

        Returns:
            当前客户端。
        """
        self._session._ensure_open()
        return self

    async def __aexit__(self, exc_type, exc_value, traceback) -> None:
        """退出上下文并释放资源.

        Args:
            exc_type: 异常类型。
            exc_value: 异常对象。
            traceback: 异常堆栈。
        """
        await self.aclose()

    async def aclose(self) -> None:
        """关闭当前客户端，仅释放本实例自建的连接池."""
        await self._session.aclose()

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: Optional[Mapping[str, Any]] = None,
        json: Optional[Mapping[str, Any]] = None,
    ) -> dict[str, Any]:
        """调用企业微信的 JSON 接口.

        Args:
            method: GET 或 POST。
            path: 以单斜线开头的相对路径，不含查询串。
            params: 使用协议字段名的查询参数。
            json: POST 请求体，使用协议字段名。

        Returns:
            保留扩展字段的响应字典。

        Raises:
            ValueError: 身份、动词或参数错误，或该操作要求专用入口。
            WorkAPIError: 企业微信拒绝请求。
        """
        return as_dict(
            await self._dispatch(method, path, params, json, asynchronous=True)
        )


class _Enterprise(_Client):
    """使用企业或下游应用令牌的异步客户端."""

    async def get_access_token(self) -> str:
        """接口英文名：gettoken.

        该接口用于获取当前企业应用的调用凭据，并在有效期内复用。

        Returns:
            当前身份的令牌字符串。
        """
        return (await self._session._atoken_record("corp"))[2]


class AsyncDownstreamClient(_Enterprise, resources.DownstreamResources):
    """由自建应用绑定的下游客户端."""


class AsyncCustomizedDownstreamClient(
    _Enterprise, resources.CustomizedDownstreamResources
):
    """由代开发应用绑定且保留其权限限制的下游客户端."""


class AsyncContactSyncClient(_Enterprise, resources.ContactsResources):
    """仅提供通讯录同步凭据可调用的接口."""


_Downstream = TypeVar("_Downstream", bound=_Enterprise)


class _Application(_Enterprise, Generic[_Downstream]):
    """提供企业回调和下游应用绑定.

    Attributes:
        callback: 创建企业数据回调的工厂。
    """

    _downstream_type: type[_Downstream]

    def __init__(self, session: identity.ApplicationSession):
        """保存应用会话及其回调工厂.

        Args:
            session: 自建或代开发应用会话。
        """
        super().__init__(session)
        self.callback = session.callback

    def for_downstream(
        self, *, corp_id: str, agent_id: int, business_type: BinaryFlag = 0
    ) -> _Downstream:
        """绑定已授权的下游应用.

        Args:
            corp_id: 目标企业标识。
            agent_id: 目标应用的正整数 ID。
            business_type: 企业或局校互联传 0，上下游传 1。

        Returns:
            保留上游身份限制的下游客户端，借用上游连接，单独取证。
        """
        parent = cast(identity.ApplicationSession, self._session)
        return self._downstream_type(
            parent.for_downstream(
                corp_id=corp_id, agent_id=agent_id, business_type=business_type
            )
        )


class AsyncClient(_Application[AsyncDownstreamClient], resources.SelfBuiltResources):
    """自建应用客户端，也可仅使用群机器人 Webhook."""

    _downstream_type = AsyncDownstreamClient

    def __init__(
        self,
        *,
        corp_id: Optional[str] = None,
        secret: Optional[str] = None,
        **options: Unpack[AsyncClientOptions],
    ):
        """配置自建应用.

        Args:
            corp_id: 企业 ID。仅使用 Webhook 时可省略。
            secret: 应用密钥。仅处理回调或 Webhook 时可省略。
            **options: AsyncClientOptions 可选参数，令牌管理器与存储互斥。
        """
        if secret is not None:
            require_binding(corp_id or "", secret)
        super().__init__(
            identity.ApplicationSession(
                corp_id=corp_id, secret=secret, **_options(options)
            )
        )

    @classmethod
    def for_contact_sync(
        cls, *, corp_id: str, secret: str, **options: Unpack[AsyncClientOptions]
    ) -> AsyncContactSyncClient:
        """创建通讯录同步助手客户端.

        Args:
            corp_id: 企业 ID。
            secret: 专用于通讯录同步的密钥。
            **options: AsyncClientOptions 可选参数，令牌管理器与存储互斥。

        Returns:
            使用独立凭据范围的通讯录客户端。
        """
        require_binding(corp_id, secret)
        return AsyncContactSyncClient(
            identity.ApplicationSession(
                corp_id=corp_id, secret=secret, _contacts=True, **_options(options)
            )
        )


class AsyncCustomizedClient(
    _Application[AsyncCustomizedDownstreamClient], resources.CustomizedResources
):
    """代开发应用客户端."""

    _downstream_type = AsyncCustomizedDownstreamClient

    def __init__(
        self,
        *,
        corp_id: str,
        permanent_code: str,
        **options: Unpack[AsyncClientOptions],
    ):
        """配置代开发应用.

        Args:
            corp_id: 企业 ID。
            permanent_code: 代开发应用永久授权码。
            **options: AsyncClientOptions 可选参数，令牌管理器与存储互斥。
        """
        require_binding(corp_id, permanent_code)
        super().__init__(
            identity.CustomizedSession(
                corp_id=corp_id, secret=permanent_code, **_options(options)
            )
        )


class _Suite(_Client):
    """共享套件令牌的异步客户端."""

    async def get_suite_access_token(self) -> str:
        """接口英文名：get_suite_token.

        该接口用于获取当前套件或代开发模板的调用凭据，并在有效期内复用。

        Returns:
            当前套件的令牌字符串。
        """
        return (await self._session._atoken_record("suite"))[2]


class AsyncAuthorizedClient(_Suite, resources.AuthorizedResources):
    """第三方套件绑定的授权企业.

    Attributes:
        callback: 创建授权企业数据回调的工厂。
    """

    def __init__(self, session: identity.SuiteSession):
        """绑定授权企业的会话.

        Args:
            session: 已配置永久授权码的派生会话。
        """
        super().__init__(session)
        self.callback = session.callback

    async def get_access_token(self) -> str:
        """接口英文名：get_corp_token.

        该接口用于获取当前授权企业的调用凭据，并在有效期内复用。

        Returns:
            当前授权企业的令牌字符串。
        """
        return (await self._session._atoken_record("corp"))[2]


class AsyncThirdPartyClient(_Suite, resources.SuiteResources):
    """第三方套件客户端.

    Attributes:
        suite_callback: 创建套件指令回调的工厂。
    """

    def __init__(
        self,
        *,
        suite_id: str,
        suite_secret: str,
        suite_ticket: Optional[identity.Ticket] = None,
        ticket_store: Optional[TicketStore] = None,
        **options: Unpack[AsyncClientOptions],
    ):
        """配置第三方套件.

        Args:
            suite_id: 套件标识。
            suite_secret: 套件密钥。
            suite_ticket: 票据或票据读取函数，与 ticket_store 二选一。
            ticket_store: 共享回调票据存储。
            **options: AsyncClientOptions 可选参数，令牌管理器与存储互斥。

        Raises:
            CallbackConfigError: 票据来源重复或缺失。
        """
        require_binding(suite_id, suite_secret)
        session = identity.SuiteSession(
            suite_id=suite_id,
            suite_secret=suite_secret,
            suite_ticket=suite_ticket,
            ticket_store=ticket_store,
            **_options(options),
        )
        super().__init__(session)
        self.suite_callback = session.suite_callback

    def for_corp(
        self, *, auth_corp_id: str, permanent_code: str
    ) -> AsyncAuthorizedClient:
        """绑定一个授权企业.

        Args:
            auth_corp_id: 授权企业 ID。
            permanent_code: 该企业对应的永久授权码。

        Returns:
            复用套件令牌和连接的客户端，首次调用时取证。
        """
        return AsyncAuthorizedClient(
            bind_corp(self._session, auth_corp_id, permanent_code)
        )


class AsyncProviderClient(_Client, resources.ProviderResources):
    """服务商客户端."""

    def __init__(
        self,
        *,
        corp_id: str,
        provider_secret: str,
        pay_key: Optional[str] = None,
        **options: Unpack[AsyncClientOptions],
    ):
        """配置服务商.

        Args:
            corp_id: 服务商企业 ID。
            provider_secret: 服务商密钥。
            pay_key: 收银台订单签名密钥，发票接口可省略。
            **options: AsyncClientOptions 可选参数，令牌管理器与存储互斥。
        """
        require_binding(corp_id, provider_secret)
        super().__init__(
            identity.ProviderSession(
                corp_id=corp_id,
                provider_secret=provider_secret,
                pay_key=pay_key,
                **_options(options),
            )
        )

    async def get_provider_access_token(self) -> str:
        """接口英文名：get_provider_token.

        该接口用于获取当前服务商的调用凭据，并在有效期内复用。

        Returns:
            当前服务商的令牌字符串。
        """
        return (await self._session._atoken_record("provider"))[2]


class AsyncBotClient(_Client, resources.BotResources):
    """智能机器人客户端."""

    def __init__(
        self, *, bot_id: str, secret: str, **options: Unpack[AsyncClientOptions]
    ):
        """配置智能机器人.

        Args:
            bot_id: 智能机器人 ID。
            secret: 机器人密钥。
            **options: AsyncClientOptions 可选参数，令牌管理器与存储互斥。
        """
        require_binding(bot_id, secret)
        super().__init__(
            identity.BotSession(bot_id=bot_id, secret=secret, **_options(options))
        )


class AsyncDeviceClient(_Client, resources.DeviceResources):
    """硬件型号绑定的设备客户端."""


class AsyncHardwareClient(_Client, resources.HardwareResources):
    """硬件型号客户端.

    Attributes:
        callback: 创建型号回调的工厂。
    """

    def __init__(
        self,
        *,
        model_id: str,
        model_secret: str,
        model_ticket: Optional[identity.Ticket] = None,
        ticket_store: Optional[TicketStore] = None,
        **options: Unpack[AsyncClientOptions],
    ):
        """配置硬件型号.

        Args:
            model_id: 型号标识。
            model_secret: 型号密钥。
            model_ticket: 型号票据或读取函数，与 ticket_store 二选一。
            ticket_store: 共享回调票据存储。
            **options: AsyncClientOptions 可选参数，令牌管理器与存储互斥。

        Raises:
            CallbackConfigError: 票据来源重复或缺失。
        """
        require_binding(model_id, model_secret)
        session = identity.HardwareSession(
            model_id=model_id,
            model_secret=model_secret,
            model_ticket=model_ticket,
            ticket_store=ticket_store,
            **_options(options),
        )
        super().__init__(session)
        self.callback = session.callback

    def for_device(self, *, device_sn: str, device_secret: str) -> AsyncDeviceClient:
        """绑定一个设备.

        Args:
            device_sn: 设备序列号。
            device_secret: 设备密钥。

        Returns:
            复用型号令牌和连接的设备客户端，首次调用时取证。
        """
        return AsyncDeviceClient(bind_device(self._session, device_sn, device_secret))
