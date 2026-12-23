"""企业微信 open_hw.open_hw 数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse
from ..credentials import (
    DeviceTokenResponse as DeviceTokenResponse,
)
from ..credentials import (
    ModelTokenResponse as ModelTokenResponse,
)


class GetDeviceSecretBody(TypedDict, total=False):
    """获取设备授权密钥的 JSON 业务字段.

    Attributes:
        auth_code: 企业绑定设备时，企业微信回调的授权code，长度为64至512个字节。 仅支持消费一次，必填。
    """

    auth_code: Required[str]


class GetDeviceSecretResponse(StatusResponse):
    """获取设备授权密钥的返回字段.

    Attributes:
        device_secret: 设备授权密钥，最长为512字节。
        device_access_token: 设备access_token,最长为512字节。
        expires_in: 设备access_token超时时间（秒）。
    """

    device_secret: JSONValue = Field(None, description="设备授权密钥，最长为512字节")
    device_access_token: JSONValue = Field(
        None, description="设备access_token,最长为512字节"
    )
    expires_in: JSONValue = Field(None, description="设备access_token超时时间（秒）")
