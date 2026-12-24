"""企业微信 oa.schedule 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONValue, RequestFields, UInt32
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
        timezone: 相对 UTC 的偏移小时数。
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
    timezone: int


class Schedule(RequestFields, total=False):
    """日程信息.

    Attributes:
        schedule_id: 更新时指定的日程标识。
        admins: 管理员列表。
        start_time: 开始时间戳，单位为秒。
        end_time: 结束时间戳，单位为秒。
        is_whole_day: 是否全天。
        attendees: 参与人列表。
        summary: 日程标题。
        description: 日程说明。
        reminders: 提醒和重复选项。
        location: 地点。
        cal_id: 所属日历标识。
    """

    schedule_id: str
    admins: list[str]
    start_time: int
    end_time: int
    is_whole_day: BinaryFlag
    attendees: list[Attendee]
    summary: str
    description: str
    reminders: ScheduleReminder
    location: str
    cal_id: str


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
        schedule: 日程信息，必填。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    schedule: Required[Schedule]
    agent_id: Annotated[UInt32, Field(alias="agentid")]


class AddResponse(StatusResponse):
    """创建日程的返回字段.

    Attributes:
        schedule_id: 日程ID。
    """

    schedule_id: JSONValue = Field(None, description="日程ID")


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

    schedule_list: JSONValue = Field(None, description="日程列表")


class GetResponse(StatusResponse):
    """获取日程的返回字段.

    Attributes:
        schedule_list: 日程列表。
    """

    schedule_list: JSONValue = Field(None, description="日程列表")


class UpdateBody(TypedDict, total=False):
    """更新日程的 JSON 业务字段.

    Attributes:
        schedule: 日程信息，必填。
        op_mode: 周期日程的操作范围。
        op_start_time: 本次操作开始生效的日程时间。
        skip_attendees: 是否保留现有参与人。
    """

    schedule: Required[Schedule]
    op_mode: UInt32
    op_start_time: UInt32
    skip_attendees: UInt32


class UpdateResponse(StatusResponse):
    """更新日程后返回的日程信息.

    Attributes:
        schedule_id: 部分更新重复日程时生成的新日程 ID。
    """

    schedule_id: Optional[str] = Field(
        None, description="部分更新重复日程时生成的新日程 ID"
    )
