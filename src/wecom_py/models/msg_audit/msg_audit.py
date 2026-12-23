"""企业微信 msg_audit.msg_audit 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue, StatusResponse


class CheckRoomAgreeBody(TypedDict, total=False):
    """查询群聊中外部成员的会话存档同意情况的 JSON 业务字段.

    Attributes:
        room_id: 待查询的roomid，协议字段 roomid，必填。
    """

    room_id: Required[Annotated[str, Field(alias="roomid")]]


class CheckRoomAgreeResponse(StatusResponse):
    """查询群聊中外部成员的会话存档同意情况的返回字段.

    Attributes:
        agree_info: 同意情况，协议字段 agreeinfo。
    """

    agree_info: JSONValue = Field(None, alias="agreeinfo", description="同意情况")


class CheckSingleAgreeBody(TypedDict, total=False):
    """查询单聊中外部成员的会话存档同意情况的 JSON 业务字段.

    Attributes:
        info: 待查询的会话信息，数组，必填。
    """

    info: Required[list[JSONObject]]


class CheckSingleAgreeResponse(StatusResponse):
    """查询单聊中外部成员的会话存档同意情况的返回字段.

    Attributes:
        agree_info: 同意情况，协议字段 agreeinfo。
    """

    agree_info: JSONValue = Field(None, alias="agreeinfo", description="同意情况")


class GetPermitUserListBody(TypedDict, total=False):
    """获取会话内容存档开启成员列表的 JSON 业务字段.

    Attributes:
        type: 拉取对应版本的开启成员列表。1表示办公版；2表示服务版；3表示企业版。非必填，不填写的时候返回全量成员列表。
    """

    type: int


class GetPermitUserListResponse(StatusResponse):
    """获取会话内容存档开启成员列表的返回字段.

    Attributes:
        ids: 设置在开启范围内的成员的userid列表。
    """

    ids: JSONValue = Field(None, description="设置在开启范围内的成员的userid列表")


class GetRobotInfoResponse(StatusResponse):
    """获取会话内容的返回字段.

    Attributes:
        data: 会话存档机器人信息。
    """

    data: JSONValue = Field(None, description="data")
