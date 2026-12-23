"""提供企业微信服务端客户端与发行版本."""

from importlib.metadata import version as _version

from .client import (
    Client,
    WorkBotClient,
    WorkCustomizedClient,
    WorkHardwareClient,
    WorkProviderClient,
    WorkThirdPartyClient,
)
from .exceptions import (
    WorkAPIError,
    WorkError,
    WorkNetworkError,
    WorkSystemError,
    WorkTransportError,
)

__all__ = [
    "__version__",
    "Client",
    "WorkCustomizedClient",
    "WorkThirdPartyClient",
    "WorkProviderClient",
    "WorkBotClient",
    "WorkHardwareClient",
    "WorkAPIError",
    "WorkError",
    "WorkNetworkError",
    "WorkSystemError",
    "WorkTransportError",
]
__version__ = _version("wecom-py")
