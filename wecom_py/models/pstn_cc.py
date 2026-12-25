"""企业微信 pstn_cc 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, StatusResponse


class CallBody(TypedDict, total=False):
    """发起语音电话的 JSON 业务字段.

    Attributes:
        callee_user_id: 需要呼叫的列表，协议字段 callee_userid，必填。
    """

    callee_user_id: Required[Annotated[list[str], Field(alias="callee_userid")]]


class CallResponse(StatusResponse):
    """发起语音电话的返回字段.

    Attributes:
        states: 自动语音来电呼叫状态列表。
    """

    states: Optional[list[JSONObject]] = Field(
        None, description="自动语音来电呼叫状态列表"
    )


class GetStatesBody(TypedDict, total=False):
    """获取接听状态的 JSON 业务字段.

    Attributes:
        callee_user_id: 用户id，协议字段 callee_userid，必填。
        call_id: 发起自动语音来电callid，协议字段 callid，必填。
    """

    callee_user_id: Required[Annotated[str, Field(alias="callee_userid")]]
    call_id: Required[Annotated[str, Field(alias="callid")]]


class GetStatesResponse(StatusResponse):
    """获取接听状态的返回字段.

    Attributes:
        is_talked: 0.表示未接听，1.表示接听，协议字段 istalked。
        call_time: 呼叫发起时间戳，协议字段 calltime。
        talk_time: 通话时长单位（s），协议字段 talktime。
        reason: 呼叫结果状态：0正常结束。
    """

    is_talked: Optional[StrictInt] = Field(
        None, alias="istalked", description="0.表示未接听，1.表示接听"
    )
    call_time: Optional[StrictInt] = Field(
        None, alias="calltime", description="呼叫发起时间戳"
    )
    talk_time: Optional[StrictInt] = Field(
        None, alias="talktime", description="通话时长单位（s）"
    )
    reason: Optional[StrictInt] = Field(None, description="呼叫结果状态：0正常结束")
