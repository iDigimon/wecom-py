"""会议室与预订记录的数据模型."""

from typing import Annotated, Any, Mapping, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    JSONObject,
    RequestFields,
    StatusResponse,
)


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

    meeting_room_id: Optional[Union[StrictInt, str]] = Field(
        None, alias="meetingroom_id", description="会议室id"
    )
    schedule: Optional[JSONObject] = Field(None, description="该会议室的预定情况")


class Coordinates(RequestFields, total=False):
    """会议室坐标.

    Attributes:
        latitude: 纬度字符串。
        longitude: 经度字符串。
    """

    latitude: str
    longitude: str


class RoomScope(RequestFields, total=False):
    """会议室使用范围.

    Attributes:
        user_list: 成员 UserID 列表。
        department_list: 部门标识列表。
    """

    user_list: list[str]
    department_list: list[int]


class AddBody(TypedDict, total=False):
    """添加会议室的 JSON 业务字段.

    Attributes:
        name: 会议室名称，最多30个字符，必填。
        capacity: 会议室所能容纳的人数，必填。
        city: 会议室所在城市。
        building: 会议室所在楼宇。
        floor: 会议室所在楼层。
        equipment: 会议室设备的类型编号列表。
        coordinate: 会议室地理坐标。
        range: 业务规则适用的成员或部门范围。
    """

    name: Required[Annotated[str, Field(max_length=30)]]
    capacity: Required[int]
    city: str
    building: str
    floor: str
    equipment: list[int]
    coordinate: Coordinates
    range: RoomScope


class AddResponse(StatusResponse):
    """添加会议室的返回字段.

    Attributes:
        meeting_room_id: 会议室的id，协议字段 meetingroom_id。
    """

    meeting_room_id: Optional[Union[StrictInt, str]] = Field(
        None, alias="meetingroom_id", description="会议室的id"
    )


class BookBody(TypedDict, total=False):
    """预定会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室id，协议字段 meetingroom_id，必填。
        subject: 会议主题。
        start_time: 会议室预订开始时间，Unix 时间戳（秒），必填。
        end_time: 会议室预订结束时间，Unix 时间戳（秒），必填。
        booker: 预订人的 UserID，必填。
        attendees: 参与人的userid列表。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    subject: str
    start_time: Required[int]
    end_time: Required[int]
    booker: Required[str]
    attendees: list[str]


class BookByMeetingBody(TypedDict, total=False):
    """通过会议预定会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室id，协议字段 meetingroom_id，必填。
        meeting_id: 会议id，仅可使用同应用创建的会议，协议字段 meetingid，必填。
        booker: 预定人的userid，必填。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    booker: Required[str]


class BookByMeetingResponse(StatusResponse):
    """通过会议预定会议室的返回字段.

    Attributes:
        booking_id: 会议室的预定的id。
        conflict_date: 会议室冲突日期列表，为当天0点的时间戳。
    """

    booking_id: Optional[str] = Field(None, description="会议室的预定的id")
    conflict_date: Optional[list[StrictInt]] = Field(
        None, description="会议室冲突日期列表，为当天0点的时间戳"
    )


class BookByScheduleBody(TypedDict, total=False):
    """通过日程预定会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室id，协议字段 meetingroom_id，必填。
        schedule_id: 会议关联日程的id，必填。
        booker: 预定人的userid，必填。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    schedule_id: Required[str]
    booker: Required[str]


class BookByScheduleResponse(StatusResponse):
    """通过日程预定会议室的返回字段.

    Attributes:
        booking_id: 会议室的预定的id。
        conflict_date: 会议室冲突日期列表，为当天0点的时间戳。
    """

    booking_id: Optional[str] = Field(None, description="会议室的预定的id")
    conflict_date: Optional[list[StrictInt]] = Field(
        None, description="会议室冲突日期列表，为当天0点的时间戳"
    )


class BookResponse(StatusResponse):
    """预定会议室的返回字段.

    Attributes:
        booking_id: 会议室的预定id。
        schedule_id: 会议关联日程的id。
    """

    booking_id: Optional[str] = Field(None, description="会议室的预定id")
    schedule_id: Optional[str] = Field(None, description="会议关联日程的id")


class CancelBookBody(TypedDict, total=False):
    """取消预定会议室的 JSON 业务字段.

    Attributes:
        booking_id: 会议室的预定id，必填。
        keep_schedule: 是否保留日程，0-同步删除 1-保留，仅对非重复日程有效。
        cancel_date: 对于重复日程，如果不填写此参数，表示取消所有重复预定；如果填写，则表示取消对应日期当天的会议室预定。
    """

    booking_id: Required[str]
    keep_schedule: BinaryFlag
    cancel_date: int


class DelBody(TypedDict, total=False):
    """删除会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室的id，协议字段 meetingroom_id，必填。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]


class EditBody(TypedDict, total=False):
    """编辑会议室的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室的id，协议字段 meetingroom_id，必填。
        name: 会议室名称，最多30个字符。
        capacity: 会议室所能容纳的人数。
        city: 会议室所在城市。
        building: 会议室所在楼宇。
        floor: 会议室所在楼层。
        equipment: 会议室设备的类型编号列表。
        coordinate: 会议室地理坐标。
        range: 业务规则适用的成员或部门范围。
    """

    meeting_room_id: Required[Annotated[int, Field(alias="meetingroom_id")]]
    name: Annotated[str, Field(max_length=30)]
    capacity: int
    city: str
    building: str
    floor: str
    equipment: list[int]
    coordinate: Coordinates
    range: RoomScope


class GetBookingInfoBody(TypedDict, total=False):
    """查询会议室的预定信息的 JSON 业务字段.

    Attributes:
        meeting_room_id: 会议室id，协议字段 meetingroom_id。
        start_time: 查询预定的起始时间，默认为当前时间。
        end_time: 查询预定的结束时间， 默认为明日0时。
        city: 会议室所在城市。
        building: 会议室所在楼宇。
        floor: 会议室所在楼层。
    """

    meeting_room_id: Annotated[int, Field(alias="meetingroom_id")]
    start_time: int
    end_time: int
    city: str
    building: str
    floor: str


class GetBookingInfoResponse(StatusResponse):
    """查询会议室的预定信息的返回字段.

    Attributes:
        booking_list: 会议室预订信息列表。
    """

    booking_list: Optional[list[JSONObject]] = Field(
        None, description="会议室预订信息列表"
    )


class ListBody(TypedDict, total=False):
    """查询会议室的 JSON 业务字段.

    Attributes:
        city: 会议室所在城市。
        building: 会议室所在楼宇。
        floor: 会议室所在楼层。
        equipment: 会议室设备的类型编号列表。
    """

    city: str
    building: str
    floor: str
    equipment: list[int]


class ListResponse(StatusResponse):
    """查询会议室的返回字段.

    Attributes:
        meeting_room_list: 满足条件的会议室列表，协议字段 meetingroom_list。
    """

    meeting_room_list: Optional[list[JSONObject]] = Field(
        None, alias="meetingroom_list", description="满足条件的会议室列表"
    )


def _check_location(body: Mapping[str, Any]) -> None:
    """按城市、楼宇和楼层的层级关系检查筛选条件.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    if "floor" in body and not body.get("building"):
        raise ValueError("floor requires building")
    if "building" in body and not body.get("city"):
        raise ValueError("building requires city")
