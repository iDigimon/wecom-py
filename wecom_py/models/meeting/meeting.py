"""企业微信 meeting.meeting 数据模型."""

from typing import Annotated, Literal, Optional, Union

from pydantic import Field, StrictInt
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
from .participants import MeetingUser


class MeetingMembers(RequestFields, total=False):
    """参会成员集合.

    Attributes:
        userid: 企业成员 UserID 列表。
    """

    userid: list[str]


class MeetingSettings(RequestFields, total=False):
    """会议安全与音视频选项.

    Attributes:
        password: 入会密码。
        enable_waiting_room: 开启等候室。
        allow_enter_before_host: 允许在主持人之前入会。
        enable_enter_mute: 0 关闭入会静音，1 开启，2 超过六人自动开启。
        allow_unmute_self: 允许成员自行解除静音。
        mute_all: 全体静音。
        allow_external_user: 允许企业外部成员入会。
        enable_screen_watermark: 开启屏幕水印。
        watermark_type: 水印类型。
        auto_record_type: 禁用录制、本地录制或云录制。
        attendee_join_auto_record: 参会人入会时开启云录制。
        enable_host_pause_auto_record: 允许主持人暂停自动录制。
        enable_interpreter: 开启同声传译。
        enable_enroll: 开启报名。
        enable_host_key: 启用主持人密钥。
        host_key: 主持人密钥。
        hosts: 主持人列表。
        remind_scope: 提醒范围。
        ring_users: 响铃通知对象。
    """

    password: str
    enable_waiting_room: bool
    allow_enter_before_host: bool
    enable_enter_mute: IntOption[Literal[0, 1, 2]]
    allow_unmute_self: bool
    mute_all: bool
    allow_external_user: bool
    enable_screen_watermark: bool
    watermark_type: int
    auto_record_type: Literal["none", "local", "cloud"]
    attendee_join_auto_record: bool
    enable_host_pause_auto_record: bool
    enable_interpreter: bool
    enable_enroll: bool
    enable_host_key: bool
    host_key: str
    hosts: MeetingMembers
    remind_scope: int
    ring_users: MeetingMembers


class MeetingReminders(RequestFields, total=False):
    """周期会议及提醒设置.

    Attributes:
        is_repeat: 是否周期性重复。
        repeat_type: 0 每日，1 每周，2 每月，7 工作日。
        is_custom_repeat: 是否自定义重复。
        repeat_until_type: 重复结束条件。
        repeat_until_count: 重复次数。
        repeat_until: 重复结束时间戳。
        repeat_interval: 重复间隔。
        repeat_day_of_week: 每周重复日。
        repeat_day_of_month: 每月重复日。
        remind_before: 会议开始前的提醒时间列表。
    """

    is_repeat: BinaryFlag
    repeat_type: IntOption[Literal[0, 1, 2, 7]]
    is_custom_repeat: BinaryFlag
    repeat_until_type: int
    repeat_until_count: int
    repeat_until: int
    repeat_interval: int
    repeat_day_of_week: list[int]
    repeat_day_of_month: list[int]
    remind_before: list[int]


class MeetingGuest(RequestFields, total=False):
    """会议外部嘉宾.

    Attributes:
        area: 必填。国家或地区代码，不带加号。
        phone_number: 必填。手机号码。
        guest_name: 嘉宾显示名称。
    """

    area: Required[str]
    phone_number: Required[str]
    guest_name: str


class CancelBody(TypedDict, total=False):
    """取消预约会议的 JSON 业务字段.

    Attributes:
        meeting_id: 会议id，仅允许取消预约状态下的会议，协议字段 meetingid，必填。
        sub_meeting_id: 周期会议中的单次会议标识，协议字段 sub_meetingid。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sub_meeting_id: Annotated[str, Field(alias="sub_meetingid")]


class CheckDeviceInMeetingBody(TypedDict, total=False):
    """获取成员设备是否入会的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        instance_id_list: 需要查询的设备实例标识列表。
        meeting_id_list: 会议 ID 列表。须为本企业创建的会议，协议字段 meetingid_list，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    instance_id_list: list[int]
    meeting_id_list: Required[Annotated[list[str], Field(alias="meetingid_list")]]


class CheckDeviceInMeetingResponse(StatusResponse):
    """获取成员设备是否入会的返回字段.

    Attributes:
        result_list: 各设备的参会状态。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="result_list")


class CreateBody(TypedDict, total=False):
    """创建预约会议的 JSON 业务字段.

    Attributes:
        admin_user_id: 会议管理员userid，协议字段 admin_userid，必填。
        title: 会议的标题，最多支持40个字节或者20个utf8字符，必填。
        meeting_start: 会议开始时间的unix时间戳。需大于当前时间。
        meeting_duration: 会议持续时间（单位秒），最小300秒，最大86399秒。
        description: 会议的描述，最多支持500个字节或者utf8字符。
        location: 会议地点,最多128个字符。
        agent_id: 企业应用标识，协议字段 agentid。
        invitees: 被邀请参会的人员。
        settings: 会议配置。
        cal_id: 关联日历的标识，第三方应用必填。
        reminders: 重复会议相关配置。
        guests: 会议嘉宾列表。
    """

    admin_user_id: Required[Annotated[str, Field(alias="admin_userid")]]
    title: Required[Annotated[str, max_utf8_bytes(40)]]
    meeting_start: UInt32
    meeting_duration: Annotated[int, Field(ge=300, le=86399)]
    description: Annotated[str, max_utf8_bytes(500)]
    location: Annotated[str, Field(max_length=128)]
    agent_id: Annotated[UInt32, Field(alias="agentid")]
    invitees: MeetingMembers
    settings: MeetingSettings
    cal_id: str
    reminders: MeetingReminders
    guests: list[MeetingGuest]


class CreateCustomerShortUrlBody(TypedDict, total=False):
    """创建用户专属参会链接的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        customer_data: 用户专属字段，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    customer_data: Required[Annotated[str, max_utf8_bytes(256)]]


class CreateCustomerShortUrlResponse(StatusResponse):
    """创建用户专属参会链接的返回字段.

    Attributes:
        meeting_short_url_customer_data: 用户专属参会链接对象。
    """

    meeting_short_url_customer_data: Optional[Union[JSONObject, list[JSONObject]]] = (
        Field(None, description="用户专属参会链接对象")
    )


class CreateResponse(StatusResponse):
    """创建预约会议的返回字段.

    Attributes:
        meeting_id: 会议id，通过此id可调用“进入会议”接口(包括小程序接口和JS-SDK接口)，以向参会人提供便捷入会入口，协议字段 meetingid。
        excess_users: 参会人中包含无效会议账号的userid，仅在购买会议专业版企业由于部分参会人无有效会议账号时返回。
        meeting_code: 会议号。
        meeting_link: 入会链接。
    """

    meeting_id: Optional[str] = Field(
        None,
        alias="meetingid",
        description="会议id，通过此id可调用“进入会议”接口(包括小程序接口和JS-SDK接口)，以向参会人提供便捷入会入口",
    )
    excess_users: Optional[list[str]] = Field(
        None,
        description="参会人中包含无效会议账号的userid，仅在购买会议专业版企业由于部分参会人无有效会议账号时返回",
    )
    meeting_code: Optional[str] = Field(None, description="会议号")
    meeting_link: Optional[str] = Field(None, description="入会链接")


class GetAttendeeListBody(TypedDict, total=False):
    """获取已参会成员列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议id，协议字段 meetingid，必填。
        sub_meeting_id: 周期性会议子会议 ID。说明：可通过查询成员的会议列表、查询会议接口获取返回的子会议 ID，即 current_sub_meeting_id。如果是周期性会议，此参数必传，协议字段 sub_meetingid。
        start_time: 查询起始时间。
        end_time: 截止时间。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 拉取参会成员条数，目前每页支持最大100条。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sub_meeting_id: Annotated[str, Field(alias="sub_meetingid")]
    start_time: UInt32
    end_time: UInt32
    cursor: str
    limit: Annotated[int, Field(ge=0, le=100)]


class GetAttendeeListResponse(StatusResponse):
    """获取已参会成员列表的返回字段.

    Attributes:
        has_more: 是否还有待拉取的成员列表。
        next_cursor: 分页用，下一次拉取列表将该字段填入cursor字段。
        attendees: 参会人列表，详见Attendee。
    """

    has_more: Optional[bool] = Field(None, description="是否还有待拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    attendees: Optional[list[JSONObject]] = Field(
        None, description="参会人列表，详见Attendee"
    )


class GetCustomerShortUrlBody(TypedDict, total=False):
    """获取用户专属参会链接的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetCustomerShortUrlResponse(StatusResponse):
    """获取用户专属参会链接的返回字段.

    Attributes:
        meeting_short_url_customer_data_list: 用户专属参会链接对象列表。
    """

    meeting_short_url_customer_data_list: Optional[list[JSONObject]] = Field(
        None, description="用户专属参会链接对象列表"
    )


class GetGuestsBody(TypedDict, total=False):
    """获取会议嘉宾列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetGuestsResponse(StatusResponse):
    """获取会议嘉宾列表的返回字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid。
        meeting_code: 入会码。
        title: 会议主题。
        guests: 嘉宾列表，详见Guest。
    """

    meeting_id: Optional[str] = Field(None, alias="meetingid", description="会议ID")
    meeting_code: Optional[str] = Field(None, description="入会码")
    title: Optional[str] = Field(None, description="会议主题")
    guests: Optional[list[JSONObject]] = Field(None, description="嘉宾列表，详见Guest")


class GetInfoBody(TypedDict, total=False):
    """获取会议详情的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，与 meeting_code 至少提供一项，协议字段 meetingid。
        meeting_code: 会议号，与 meeting_id 至少提供一项。
        sub_meeting_id: 周期会议中的单次会议标识，协议字段 sub_meetingid。
    """

    meeting_id: Annotated[str, Field(alias="meetingid")]
    meeting_code: str
    sub_meeting_id: Annotated[str, Field(alias="sub_meetingid")]


class GetInfoResponse(StatusResponse):
    """获取会议详情的返回字段.

    Attributes:
        admin_user_id: 会议管理员的userId，协议字段 admin_userid。
        title: 会议的标题，最大60个字节。
        meeting_start: 会议开始时间的unix时间戳。
        meeting_duration: 会议时长。
        description: 会议的描述，最大600字节。
        location: 会议地点,最多128个字符。
        main_department: 发起人所在部门。
        status: 会议的状态，1：待开始，2：会议中，3：已结束，4：已取消，5：已过期。
        agent_id: 企业应用标识，协议字段 agentid。
        attendees: 会议成员。
        settings: 会议配置，详见Settings。
        cal_id: 关联的日历标识。
        reminders: 重复会议相关配置，详见Reminders。
        meeting_code: 会议号。
        meeting_link: 入会链接。
        meeting_type: 会议类型，1 表示周期性会议。
        guests: 会议嘉宾信息。
        has_vote: 会议是否有投票。
        sub_meetings: 周期性会议的子会议信息。
        has_more_sub_meeting: 是否还有更多子会议特例，1 表示有。
        remain_sub_meetings: 剩余子会议场数。
        current_sub_meeting_id: 当前或即将开始的子会议标识，协议字段 current_sub_meetingid。
        sub_repeat_list: 周期性会议分段信息。
    """

    admin_user_id: Optional[str] = Field(
        None, alias="admin_userid", description="会议管理员的userId"
    )
    title: Optional[str] = Field(None, description="会议的标题，最大60个字节")
    meeting_start: Optional[StrictInt] = Field(
        None, description="会议开始时间的unix时间戳"
    )
    meeting_duration: Optional[StrictInt] = Field(None, description="会议时长")
    description: Optional[str] = Field(None, description="会议的描述，最大600字节")
    location: Optional[str] = Field(None, description="会议地点,最多128个字符")
    main_department: Optional[StrictInt] = Field(None, description="发起人所在部门")
    status: Optional[StrictInt] = Field(
        None,
        description="会议的状态，1：待开始，2：会议中，3：已结束，4：已取消，5：已过期",
    )
    agent_id: Optional[Union[StrictInt, str]] = Field(
        None, alias="agentid", description="agentid"
    )
    attendees: Optional[JSONObject] = Field(None, description="会议成员")
    settings: Optional[JSONObject] = Field(None, description="会议配置，详见Settings")
    cal_id: Optional[str] = Field(None, description="cal_id")
    reminders: Optional[JSONObject] = Field(
        None, description="重复会议相关配置，详见Reminders"
    )
    meeting_code: Optional[str] = Field(None, description="会议号")
    meeting_link: Optional[str] = Field(None, description="入会链接")
    meeting_type: Optional[int] = Field(None, description="会议类型，1 表示周期性会议")
    guests: Optional[Union[JSONObject, list[JSONObject]]] = Field(
        None, description="会议嘉宾信息"
    )
    has_vote: Optional[bool] = Field(None, description="会议是否有投票")
    sub_meetings: Optional[Union[JSONObject, list[JSONObject]]] = Field(
        None, description="周期性会议的子会议信息"
    )
    has_more_sub_meeting: Optional[int] = Field(
        None, description="是否还有更多子会议特例，1 表示有"
    )
    remain_sub_meetings: Optional[int] = Field(None, description="剩余子会议场数")
    current_sub_meeting_id: Optional[str] = Field(
        None, alias="current_sub_meetingid", description="当前或即将开始的子会议标识"
    )
    sub_repeat_list: Optional[list[JSONObject]] = Field(
        None, description="周期性会议分段信息"
    )


class GetInviteesBody(TypedDict, total=False):
    """获取会议受邀成员列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议id，协议字段 meetingid，必填。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    cursor: str


class GetInviteesResponse(StatusResponse):
    """获取会议受邀成员列表的返回字段.

    Attributes:
        has_more: 是否还有尚未拉取的成员列表。
        next_cursor: 当“has_more”为 true 时，下次查询时输入参数“cursor”的值。
        invitees: 受邀成员列表，详见Invitee。
    """

    has_more: Optional[bool] = Field(None, description="是否还有尚未拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="当“has_more”为 true 时，下次查询时输入参数“cursor”的值"
    )
    invitees: Optional[list[JSONObject]] = Field(
        None, description="受邀成员列表，详见Invitee"
    )


class GetQualityBody(TypedDict, total=False):
    """获取会议健康度的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        sub_meeting_id: 周期性子会议ID说明：可通过查询成员的会议列表、查询会议接口获取返回的子会议 ID，即 current_sub_meetingid；如果是周期性会议，此参数必传，协议字段 sub_meetingid。
        start_time: 查询起始时间，必填。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 分页大小，默认50，最大50。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sub_meeting_id: Annotated[str, Field(alias="sub_meetingid")]
    start_time: Required[int]
    cursor: str
    limit: Annotated[int, Field(le=50)]


class GetQualityResponse(StatusResponse):
    """获取会议健康度的返回字段.

    Attributes:
        quality: 健康度：。
        audio_quality: 音频质量：。
        video_quality: 视频质量：。
        screen_share_quality: 共享屏幕质量：。
        network_quality: 网络质量：。
        problems: 告警的具体问题列表。
        attendees: 参会人员健康度列表（按成员入会时间正序排列，入会越早的在越上面。
        next_cursor: 分页用，下一次拉取列表将该字段填入cursor字段。
        has_more: 是否还有待拉取的列表。
    """

    quality: Optional[int] = Field(None, description="健康度：")
    audio_quality: Optional[int] = Field(None, description="音频质量：")
    video_quality: Optional[int] = Field(None, description="视频质量：")
    screen_share_quality: Optional[int] = Field(None, description="共享屏幕质量：")
    network_quality: Optional[int] = Field(None, description="网络质量：")
    problems: Optional[list[str]] = Field(None, description="告警的具体问题列表")
    attendees: Optional[list[JSONObject]] = Field(
        None,
        description="参会人员健康度列表（按成员入会时间正序排列，入会越早的在越上面",
    )
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    has_more: Optional[bool] = Field(None, description="是否还有待拉取的列表")


class GetRealTimeAttendeeListBody(TypedDict, total=False):
    """获取实时会中成员列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议id，协议字段 meetingid，必填。
        sub_meeting_id: 周期性会议子会议 ID。说明：可通过查询成员的会议列表、查询会议接口获取返回的子会议 ID，即 current_sub_meetingid。如果是周期性会议，此参数必传，协议字段 sub_meetingid。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 单次查询返回的数量，最大50条。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sub_meeting_id: Annotated[str, Field(alias="sub_meetingid")]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=50)]


class GetRealTimeAttendeeListResponse(StatusResponse):
    """获取实时会中成员列表的返回字段.

    Attributes:
        status: 实时参会查询状态。
        has_more: 是否还有更多的成员列表。
        next_cursor: 分页用，下一次拉取列表将该字段填入cursor字段。
        attendees: 参会人列表，详见Attendee。
    """

    status: Optional[str] = Field(None, description="status")
    has_more: Optional[bool] = Field(None, description="是否还有更多的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    attendees: Optional[list[JSONObject]] = Field(
        None, description="参会人列表，详见Attendee"
    )


class GetUserMeetingIdBody(TypedDict, total=False):
    """获取成员会议ID列表的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        cursor: 上一次调用时返回的cursor，初次调用可以填"0"。
        begin_time: 开始时间。
        end_time: 结束时间，时间跨度不超过180天。如果begin_time和end_time都没填的话，默认end_time为当前时间。
        limit: 每次拉取的数据量，默认值和最大值都为100。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    begin_time: UInt32
    end_time: UInt32
    limit: Annotated[int, Field(ge=0, le=100)]


class GetUserMeetingIdResponse(StatusResponse):
    """获取成员会议ID列表的返回字段.

    Attributes:
        next_cursor: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，next_cursor为未返回或者为空字符串表示数据已取完。
        meeting_id_list: 会议ID列表，可能为空，协议字段 meetingid_list。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，next_cursor为未返回或者为空字符串表示数据已取完",
    )
    meeting_id_list: Optional[list[str]] = Field(
        None, alias="meetingid_list", description="会议ID列表，可能为空"
    )


class SetGuestsBody(TypedDict, total=False):
    """更新会议嘉宾列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        guests: 会议嘉宾列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    guests: Required[list[MeetingGuest]]


class SetInviteesBody(TypedDict, total=False):
    """更新会议受邀成员列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        invitees: 受邀成员列表。最大支持2000人。与企业所购在线会议室最大方数相关。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    invitees: list[MeetingUser]


class UpdateBody(TypedDict, total=False):
    """修改预约会议的 JSON 业务字段.

    Attributes:
        meeting_id: 会议id，仅允许修改预约状态下的会议，协议字段 meetingid，必填。
        title: 会议的标题，最多支持40个字节或者20个utf8字符。
        meeting_start: 会议开始时间的 Unix 时间戳。
        meeting_duration: 会议持续时长，单位为秒。
        description: 会议的描述，最多支持500个字节或者utf8字符。
        location: 会议地点,最多128个字符。
        invitees: 被邀请参会的人员。
        settings: 会议配置。
        cal_id: 关联的日历标识。
        reminders: 重复会议相关配置。
        remind_time: 相对于会议开始时间的提醒提前量，单位为秒。
        agent_id: 旧第三方多应用套件的应用 ID，协议字段 agentid。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    title: Annotated[str, max_utf8_bytes(40)]
    meeting_start: UInt32
    meeting_duration: Annotated[int, Field(ge=300, le=86399)]
    description: Annotated[str, max_utf8_bytes(500)]
    location: Annotated[str, Field(max_length=128)]
    invitees: MeetingMembers
    settings: MeetingSettings
    cal_id: str
    reminders: MeetingReminders
    remind_time: Annotated[int, Field(ge=0)]
    agent_id: Annotated[int, Field(alias="agentid")]


class UpdateResponse(StatusResponse):
    """修改预约会议的返回字段.

    Attributes:
        excess_users: 参会人中包含无效会议账号的userid，仅在购买会议专业版企业由于部分参会人无有效会议账号时返回。
    """

    excess_users: Optional[list[str]] = Field(
        None,
        description="参会人中包含无效会议账号的userid，仅在购买会议专业版企业由于部分参会人无有效会议账号时返回",
    )
