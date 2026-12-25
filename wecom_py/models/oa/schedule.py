"""企业微信 oa.schedule 数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONObject,
    RequestFields,
    UInt32,
    max_utf8_bytes,
)
from ...core.models import StatusResponse as StatusResponse


class Attendee(RequestFields, total=False):
    """日程参与人.

    Attributes:
        userid: 必填。成员 UserID。
    """

    userid: Required[str]


class ScheduleReminder(RequestFields, total=False):
    """日程提醒和重复选项.

    Attributes:
        is_remind: 是否提醒。
        remind_before_event_secs: 开始前多少秒提醒。
        remind_time_diffs: 相对于开始时间的提醒偏移量，单位为秒。
        is_repeat: 是否重复。
        repeat_type: 重复类型。
        repeat_until: 重复截止时间戳。
        is_custom_repeat: 是否使用自定义周期。
        repeat_interval: 重复间隔。
        repeat_day_of_week: 星期列表。
        repeat_day_of_month: 月份中的日期列表。
        timezone: 相对 UTC 的偏移小时数，取值为 -12 到 12，默认东八区。
    """

    is_remind: BinaryFlag
    remind_before_event_secs: int
    remind_time_diffs: list[int]
    is_repeat: BinaryFlag
    repeat_type: int
    repeat_until: int
    is_custom_repeat: BinaryFlag
    repeat_interval: int
    repeat_day_of_week: list[int]
    repeat_day_of_month: list[int]
    timezone: Annotated[int, Field(ge=-12, le=12)]


class Schedule(RequestFields, total=False):
    """创建和更新日程共用的日程信息.

    Attributes:
        organizer: 旧版日程使用的组织者 UserID，更新时不能改变。
        admins: 管理员列表。
        start_time: 必填。开始时间戳，单位为秒。
        end_time: 必填。结束时间戳，单位为秒，不得早于开始时间。
        is_whole_day: 是否全天。
        attendees: 参与人列表。
        summary: 日程标题。
        description: 日程说明。
        reminders: 提醒和重复选项。
        location: 地点。
        cal_id: 所属日历标识，第三方应用创建日程时必填，最多 64 字节。
    """

    organizer: Annotated[str, Field(pattern=r"\S")]
    admins: list[str]
    start_time: Required[UInt32]
    end_time: Required[UInt32]
    is_whole_day: BinaryFlag
    attendees: list[Attendee]
    summary: str
    description: str
    reminders: ScheduleReminder
    location: str
    cal_id: Annotated[str, Field(pattern=r"\S"), max_utf8_bytes(64)]


class UpdateSchedule(Schedule, total=False):
    """更新已有日程所需的日程信息.

    Attributes:
        schedule_id: 必填。创建日程后返回的日程标识。
    """

    schedule_id: Required[Annotated[str, Field(pattern=r"\S")]]


class AddAttendeesBody(TypedDict, total=False):
    """新增日程参与者的 JSON 业务字段.

    Attributes:
        schedule_id: 日程ID。创建日程时返回的ID，必填。
        attendees: 日程参与者列表。累计最多支持1000人。
    """

    schedule_id: Required[str]
    attendees: list[Attendee]


class AddBody(TypedDict, total=False):
    """创建日程的 JSON 业务字段.

    Attributes:
        schedule: 日程信息，结束时间不得早于开始时间，必填。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    schedule: Required[Schedule]
    agent_id: Annotated[UInt32, Field(alias="agentid")]


class AddResponse(StatusResponse):
    """创建日程的返回字段.

    Attributes:
        schedule_id: 日程ID。
    """

    schedule_id: Optional[str] = Field(None, description="日程ID")


class DelAttendeesBody(TypedDict, total=False):
    """删除日程参与者的 JSON 业务字段.

    Attributes:
        schedule_id: 日程ID。创建日程时返回的ID，必填。
        attendees: 日程参与者列表，最多可添加1000人。
    """

    schedule_id: Required[str]
    attendees: list[Attendee]


class DelBody(TypedDict, total=False):
    """取消日程的 JSON 业务字段.

    Attributes:
        schedule_id: 日程ID，必填。
        op_mode: 周期日程的操作范围。
        op_start_time: 本次操作开始生效的日程时间。
    """

    schedule_id: Required[str]
    op_mode: UInt32
    op_start_time: UInt32


class GetBody(TypedDict, total=False):
    """获取日程的 JSON 业务字段.

    Attributes:
        schedule_id_list: 日程ID列表。一次最多拉取1000条，必填。
    """

    schedule_id_list: Required[list[str]]


class GetByCalendarBody(TypedDict, total=False):
    """获取日历下的日程列表的 JSON 业务字段.

    Attributes:
        cal_id: 日历ID，必填。
        offset: 分页，偏移量, 默认为0。
        limit: 分页，预期请求的数据量，默认为500，取值范围 1 ~ 1000。
    """

    cal_id: Required[str]
    offset: int
    limit: Annotated[int, Field(le=1000, ge=1)]


class GetByCalendarResponse(StatusResponse):
    """获取日历下的日程列表的返回字段.

    Attributes:
        schedule_list: 日程列表。
    """

    schedule_list: Optional[list[JSONObject]] = Field(None, description="日程列表")


class GetResponse(StatusResponse):
    """获取日程的返回字段.

    Attributes:
        schedule_list: 日程列表。
    """

    schedule_list: Optional[list[JSONObject]] = Field(None, description="日程列表")


class UpdateBody(TypedDict, total=False):
    """更新日程的 JSON 业务字段.

    Attributes:
        schedule: 日程信息，结束时间不得早于开始时间，必填。
        op_mode: 重复日程的修改范围，0 修改全部，1 只修改本次，2 修改本次及以后。
        op_start_time: 模式 1、2 必填，目标周期原来的开始时间戳，单位为秒。
        skip_attendees: 1 保留现有参与人，0 更新参与人。
    """

    schedule: Required[UpdateSchedule]
    op_mode: IntOption[Literal[0, 1, 2]]
    op_start_time: UInt32
    skip_attendees: BinaryFlag


def _check_times(body: Mapping[str, Any]) -> None:
    """校验创建和更新日程共用的起止时间顺序.

    Args:
        body: 已完成类型校验的日程请求体。

    Raises:
        ValueError: 结束时间早于开始时间。
    """
    schedule = body["schedule"]
    if schedule["end_time"] < schedule["start_time"]:
        raise ValueError("schedule.end_time cannot precede schedule.start_time")


def _check_update(body: Mapping[str, Any]) -> None:
    """校验部分修改重复日程时的周期选择、起止日期和重复方式.

    Args:
        body: 已通过 UpdateBody 类型校验的协议请求体。

    Raises:
        ValueError: 缺少原周期时间、修改到更早的日期或把单次日程设为重复。
    """
    _check_times(body)
    mode = body.get("op_mode", 0)
    if mode == 0:
        return
    if "op_start_time" not in body:
        raise ValueError("op_start_time is required for op_mode 1 or 2")
    schedule = body["schedule"]
    reminders = schedule.get("reminders", {})
    if mode == 1 and reminders.get("is_repeat") == 1:
        raise ValueError("op_mode 1 cannot create a repeating schedule")
    # 允许在同一自然日内提前，原周期是否存在由企业微信校验。
    offset = reminders.get("timezone", 8) * 3600
    day_start = (body["op_start_time"] + offset) // 86400 * 86400 - offset
    if min(schedule["start_time"], schedule["end_time"]) < day_start:
        raise ValueError("The schedule cannot precede the day of op_start_time")


class UpdateResponse(StatusResponse):
    """更新日程后返回的日程信息.

    Attributes:
        schedule_id: 部分更新重复日程时生成的新日程 ID。
    """

    schedule_id: Optional[str] = Field(
        None, description="部分更新重复日程时生成的新日程 ID"
    )
