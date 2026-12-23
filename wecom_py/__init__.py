"""提供企业微信服务端客户端与发行版本."""

from importlib.metadata import version as _version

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

__all__ = [
    "__version__",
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
__version__ = _version("wecom-py")
