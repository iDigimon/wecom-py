"""企业微信 open_hw.model 数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue
from ...core.models import StatusResponse as StatusResponse


class RegisterSnBody(TypedDict, total=False):
    """录入设备的 JSON 业务字段.

    Attributes:
        device_sn: 设备SN（全局唯一），必填。
    """

    device_sn: Required[str]


class RegisterSnResponse(StatusResponse):
    """录入设备的返回字段.

    Attributes:
        qr_code: 设备静态二维码。
    """

    qr_code: JSONValue = Field(None, description="设备静态二维码")


class UnregisterSnBody(TypedDict, total=False):
    """删除设备的 JSON 业务字段.

    Attributes:
        device_sn: 设备SN，必填。
    """

    device_sn: Required[str]
