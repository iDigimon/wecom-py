"""企业微信 oa.meeting_room.book_info 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, StatusResponse


class GetBody(TypedDict, total=False):
    """根据会议室预定ID查询预定详情的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室id，协议字段 meetingroom_id，必填。
        booking_id: 会议室的预定id，必填。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    booking_id: Required[str]


class GetResponse(StatusResponse):
    """根据会议室预定ID查询预定详情的返回字段.

    Attributes:
        meeting_room_id: 会议室id，协议字段 meetingroom_id。
        schedule: 该会议室的预定情况。
    """

    meeting_room_id: JSONValue = Field(
        None, alias="meetingroom_id", description="会议室id"
    )
    schedule: JSONValue = Field(None, description="该会议室的预定情况")
