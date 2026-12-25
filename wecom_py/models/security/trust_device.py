"""企业微信 security.trust_device 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class TrustedDevice(RequestFields, total=False):
    """导入的可信设备.

    Attributes:
        system: 必填。操作系统。
        mac_addr: 网卡地址列表，Windows 设备必填。
        motherboard_uuid: 主板标识。
        harddisk_uuid: 硬盘序列号列表。
        domain: 域名。
        pc_name: 计算机名。
        seq_no: Mac 序列号，导入 Mac 时必填。
    """

    system: Required[Literal["Windows", "Mac"]]
    mac_addr: list[str]
    motherboard_uuid: str
    harddisk_uuid: list[str]
    domain: str
    pc_name: str
    seq_no: str


class ApproveBody(TypedDict, total=False):
    """确认为可信设备的 JSON 业务字段.

    Attributes:
        device_code_list: 设备编码列表，必填。
    """

    device_code_list: Required[list[str]]


class ApproveResponse(StatusResponse):
    """确认为可信设备的返回字段.

    Attributes:
        success_list: 确认成功设备code列表。
        fail_list: 确认失败设备code列表。
    """

    success_list: Optional[list[str]] = Field(None, description="确认成功设备code列表")
    fail_list: Optional[list[str]] = Field(None, description="确认失败设备code列表")


class DeleteBody(TypedDict, total=False):
    """删除设备信息的 JSON 业务字段.

    Attributes:
        type: 查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备，必填。
        device_code_list: 设备编码列表，必填。
    """

    type: Required[IntOption[Literal[1, 2, 3]]]
    device_code_list: Required[list[str]]


class GetByUserBody(TypedDict, total=False):
    """获取成员使用设备的 JSON 业务字段.

    Attributes:
        last_login_user_id: 最后登录的成员userid，协议字段 last_login_userid，必填。
        type: 查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备，必填。
    """

    last_login_user_id: Required[Annotated[str, Field(alias="last_login_userid")]]
    type: Required[IntOption[Literal[1, 2, 3]]]


class GetByUserResponse(StatusResponse):
    """获取成员使用设备的返回字段.

    Attributes:
        device_list: 可信设备列表。
    """

    device_list: Optional[list[JSONObject]] = Field(None, description="device_list")


class ImportBody(TypedDict, total=False):
    """导入可信企业设备的 JSON 业务字段.

    Attributes:
        device_list: 可信设备列表，必填。
    """

    device_list: Required[list[TrustedDevice]]


class ImportResponse(StatusResponse):
    """导入可信企业设备的返回字段.

    Attributes:
        result: 各处理对象对应的执行结果。
    """

    result: Optional[list[JSONObject]] = Field(None, description="result")


class ListBody(TypedDict, total=False):
    """获取设备信息的 JSON 业务字段.

    Attributes:
        cursor: 分页cursor,用于获取分页数据。
        limit: 查询返回的最大记录数，最高不超过100，默认为100。
        type: 查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备，必填。
    """

    cursor: str
    limit: Annotated[int, Field(le=100)]
    type: Required[IntOption[Literal[1, 2, 3]]]


class ListResponse(StatusResponse):
    """获取设备信息的返回字段.

    Attributes:
        device_list: 可信设备列表。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
    """

    device_list: Optional[list[JSONObject]] = Field(None, description="device_list")
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )


class RejectBody(TypedDict, total=False):
    """驳回可信设备申请的 JSON 业务字段.

    Attributes:
        device_code_list: 设备编码列表，必填。
    """

    device_code_list: Required[list[str]]


class RejectResponse(StatusResponse):
    """驳回可信设备申请的返回字段.

    Attributes:
        success_list: 驳回成功设备code列表。
        fail_list: 驳回失败设备code列表。
    """

    success_list: Optional[list[str]] = Field(None, description="驳回成功设备code列表")
    fail_list: Optional[list[str]] = Field(None, description="驳回失败设备code列表")
