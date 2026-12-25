"""企业微信 msg_audit.msg_audit 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)


class Conversation(RequestFields, total=False):
    """需要确认存档同意状态的单聊.

    Attributes:
        userid: 必填。企业成员 UserID。
        exteranalopenid: 必填。外部成员标识，保留该接口的协议拼写。
    """

    userid: Required[str]
    exteranalopenid: Required[str]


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

    agree_info: Optional[list[JSONObject]] = Field(
        None, alias="agreeinfo", description="同意情况"
    )


class CheckSingleAgreeBody(TypedDict, total=False):
    """查询单聊中外部成员的会话存档同意情况的 JSON 业务字段.

    Attributes:
        info: 待查询的会话信息，数组，必填。
    """

    info: Required[list[Conversation]]


class CheckSingleAgreeResponse(StatusResponse):
    """查询单聊中外部成员的会话存档同意情况的返回字段.

    Attributes:
        agree_info: 同意情况，协议字段 agreeinfo。
    """

    agree_info: Optional[list[JSONObject]] = Field(
        None, alias="agreeinfo", description="同意情况"
    )


class GetPermitUserListBody(TypedDict, total=False):
    """获取会话内容存档开启成员列表的 JSON 业务字段.

    Attributes:
        type: 拉取对应版本的开启成员列表。1表示办公版；2表示服务版；3表示企业版。非必填，不填写的时候返回全量成员列表。
    """

    type: IntOption[Literal[1, 2, 3]]


class GetPermitUserListResponse(StatusResponse):
    """获取会话内容存档开启成员列表的返回字段.

    Attributes:
        ids: 设置在开启范围内的成员的userid列表。
    """

    ids: Optional[list[str]] = Field(
        None, description="设置在开启范围内的成员的userid列表"
    )


class GetRobotInfoResponse(StatusResponse):
    """获取会话内容的返回字段.

    Attributes:
        data: 会话存档机器人信息。
    """

    data: Optional[JSONObject] = Field(None, description="data")
