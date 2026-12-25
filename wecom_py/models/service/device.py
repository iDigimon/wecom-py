"""服务商设备与绑定信息的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse, max_utf8_bytes


class AddDeviceBody(TypedDict, total=False):
    """添加设备实例的 JSON 业务字段.

    Attributes:
        model_id: 设备的型号id，在服务商管理端添加设备型号之后，可以查看型号id，必填。
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同，必填。
    """

    model_id: Required[str]
    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]


class AddDeviceResponse(StatusResponse):
    """添加设备实例的返回字段.

    Attributes:
        device_info: 硬件设备信息。
    """

    device_info: Optional[JSONObject] = Field(None, description="device_info")


class DelDeviceBody(TypedDict, total=False):
    """删除设备实例的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同，必填。
    """

    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]


class FetchDeviceLogBody(TypedDict, total=False):
    """上传设备日志的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，必填。
        hint: 提示参数，企业微信后台会将此参数透传给设备，设备可根据此参数来决定要上传哪部分日志，服务商可根据实际业务需求来使用此参数，最长为128字节。
    """

    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]
    hint: Annotated[str, max_utf8_bytes(128)]


class GetDeviceAuthInfoBody(TypedDict, total=False):
    """查询设备绑定信息的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，必填。
    """

    device_sn: Required[str]


class GetDeviceAuthInfoResponse(StatusResponse):
    """查询设备绑定信息的返回字段.

    Attributes:
        auth_corp_info: 授权企业信息。
        device_info: 硬件设备信息。
    """

    auth_corp_info: Optional[JSONObject] = Field(None, description="auth_corp_info")
    device_info: Optional[JSONObject] = Field(None, description="device_info")


class ListDeviceBody(TypedDict, total=False):
    """获取设备列表的 JSON 业务字段.

    Attributes:
        offset: 用于分页拉取数据，表示偏移量。
        limit: 用于分页拉取数据，表示请求的数据条数。
    """

    offset: int
    limit: int


class ListDeviceResponse(StatusResponse):
    """获取设备列表的返回字段.

    Attributes:
        device_list: 设备信息列表。
    """

    device_list: Optional[list[JSONObject]] = Field(None, description="设备信息列表")


class ResetSecretNoBody(TypedDict, total=False):
    """重置设备SecretNo的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同，必填。
    """

    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]


class SetPrinterSupportStateBody(TypedDict, total=False):
    """设置打印机支持状态的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同，必填。
        not_supported_printer: 是否支持打印机，1：不支持，0：支持，必填。
    """

    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]
    not_supported_printer: Required[bool]
