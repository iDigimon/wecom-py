"""按需导出企业微信服务端客户端、凭据管理器、异常和发行版本."""

from importlib import import_module as _import_module
from typing import TYPE_CHECKING

__all__ = [
    "__version__",
    "TokenManager",
    "AsyncClient",
    "AsyncCustomizedClient",
    "AsyncThirdPartyClient",
    "AsyncProviderClient",
    "AsyncBotClient",
    "AsyncHardwareClient",
    "Client",
    "CustomizedClient",
    "ThirdPartyClient",
    "ProviderClient",
    "BotClient",
    "HardwareClient",
    "CallbackConfigError",
    "CallbackDecryptError",
    "CallbackError",
    "CallbackFormatError",
    "CallbackIdentityError",
    "CallbackSignatureError",
    "TicketError",
    "WorkAPIError",
    "WorkError",
    "WorkNetworkError",
    "WorkSystemError",
    "WorkTransportError",
]


def __dir__() -> list[str]:
    """列出所有公开名称，不触发延迟导入.

    Returns:
        已加载的模块属性及尚未使用的公开名称。
    """
    return sorted(set(globals()).union(__all__))


if TYPE_CHECKING:
    from ._credentials import TokenManager
    from .async_client import (
        AsyncBotClient,
        AsyncClient,
        AsyncCustomizedClient,
        AsyncHardwareClient,
        AsyncProviderClient,
        AsyncThirdPartyClient,
    )
    from .client import (
        BotClient,
        Client,
        CustomizedClient,
        HardwareClient,
        ProviderClient,
        ThirdPartyClient,
    )
    from .exceptions import (
        CallbackConfigError,
        CallbackDecryptError,
        CallbackError,
        CallbackFormatError,
        CallbackIdentityError,
        CallbackSignatureError,
        TicketError,
        WorkAPIError,
        WorkError,
        WorkNetworkError,
        WorkSystemError,
        WorkTransportError,
    )

    __version__: str
else:

    def __getattr__(name: str) -> object:
        """首次访问公开名称时导入并缓存对应对象.

        Args:
            name: 包根导出的名称。

        Returns:
            对应的类型或发行版本字符串。

        Raises:
            AttributeError: 名称不在公开导出列表中。
        """
        if name not in __all__:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
        if name == "__version__":
            from importlib.metadata import version

            value = version("wecom-py")
        else:
            if name == "TokenManager":
                module = "._credentials"
            elif name.endswith("Client"):
                module = ".async_client" if name.startswith("Async") else ".client"
            else:
                module = ".exceptions"
            value = getattr(_import_module(module, __name__), name)
        globals()[name] = value
        return value
