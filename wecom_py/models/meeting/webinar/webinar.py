"""企业微信 meeting.webinar.webinar 数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ....core.models import IntOption, JSONObject, RequestFields, UInt32
from ....core.models import StatusResponse as StatusResponse
from ..participants import MeetingUser


class WebinarMedia(RequestFields, total=False):
    """研讨会音视频和录制选项.

    Attributes:
        enable_enter_mute: 入会静音。
        allow_unmute_self: 允许自行解除静音。
        allow_enter_before_host: 允许提前入会。
        enable_screen_watermark: 开启屏幕水印。
        watermark_type: 水印类型。
        allow_external_user: 允许外部成员加入。
        auto_record_type: 自动录制类型。
        attendee_join_auto_record: 参会人加入时录制。
        enable_host_pause_auto_record: 允许主持人暂停录制。
    """

    enable_enter_mute: bool
    allow_unmute_self: bool
    allow_enter_before_host: bool
    enable_screen_watermark: bool
    watermark_type: int
    allow_external_user: bool
    auto_record_type: str
    attendee_join_auto_record: bool
    enable_host_pause_auto_record: bool


class WebinarGuest(RequestFields, total=False):
    """研讨会嘉宾.

    Attributes:
        guest_type: 必填。1 内部嘉宾，2 外部嘉宾。
        userid: 内部成员 UserID。
        area: 国家或地区代码。
        phone_number: 手机号码。
        guest_name: 嘉宾名称。
        email: 邮箱地址。
    """

    guest_type: Required[IntOption[Literal[1, 2]]]
    userid: str
    area: int
    phone_number: str
    guest_name: str
    email: str


class CancelBody(TypedDict, total=False):
    """取消网络研讨会的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class CreateBody(TypedDict, total=False):
    """创建网络研讨会的 JSON 业务字段.

    Attributes:
        admin_user_id: 网络研讨会管理员userid，协议字段 admin_userid，必填。
        title: 网络研讨会主题（1~255位字符长度），必填。
        sponsor: 主办方名称（1~40位字符长度）。
        start_time: 会议开始时间戳（单位秒），不能少于当前时间戳半小时以上，必填。
        end_time: 会议结束时间戳（单位秒），必填。
        admission_type: 观众观看条件，0 公开，1 须报名，2 须输入密码，必填。
        hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。 注意：修改时传入，则会覆盖原有设置。
        password: 观众观看密码（4~6位数字），当 admission_type = 2 时必传，且仅当 admission_type = 2 时才生效。
        cover_url: 网络研讨会封面地址。
        description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。该参数需要开启活动页配置（activity_page）。
        enable_guest_invite_link: 是否允许通过邀请链接自动成为嘉宾，默认 False。
        media_setting: 媒体参数配置。
        enable_qa: 是否开启问答，默认 True。
        sensitive_words: 聊天敏感词，包含敏感词的观众公共聊天将不会出现在您的会议中，最多可添加50个敏感词，单个敏感词限制10个中文字符长度。
        enable_manual_check: 是否开启人工审核，默认 False。
        activity_page: 是否开启活动页，默认 True。
        display_number_of_attendees: 启用 activity_page 后，传 1 显示已报名或已预约人数（默认），传 0 隐藏。
        playback_for_audience: 是否允许观众观看回放，必填。开启时须将 auto_record_type 设为 "cloud"。
        preparation_mode: 是否开启准备模式。
    """

    admin_user_id: Required[Annotated[str, Field(alias="admin_userid")]]
    title: Required[str]
    sponsor: str
    start_time: Required[Annotated[str, Field(pattern=r"^[0-9]+$")]]
    end_time: Required[Annotated[str, Field(pattern=r"^[0-9]+$")]]
    admission_type: Required[IntOption[Literal[0, 1, 2]]]
    hosts: list[MeetingUser]
    password: Annotated[str, Field(pattern=r"^[0-9]{4,6}$")]
    cover_url: str
    description: str
    enable_guest_invite_link: bool
    media_setting: WebinarMedia
    enable_qa: bool
    sensitive_words: list[str]
    enable_manual_check: bool
    activity_page: bool
    display_number_of_attendees: UInt32
    playback_for_audience: Required[bool]
    preparation_mode: bool


class CreateResponse(StatusResponse):
    """创建网络研讨会的返回字段.

    Attributes:
        title: 网络研讨会主题。
        meeting_id: 网络研讨会ID，协议字段 meetingid。
        meeting_code: 网络研讨会的会议号。
        start_time: 会议开始时间戳（单位秒）。
        end_time: 会议结束时间戳（单位秒）。
        admission_type: 观众观看限制类型：。
        password: 观众观看密码（4~6位数字）。
        audience_join_link: 观众入会链接。
        guest_join_link: 嘉宾入会链接。
        manual_check_link: 人工审核链接。
        manual_check_password: 人工审核密码。
    """

    title: Optional[str] = Field(None, description="网络研讨会主题")
    meeting_id: Optional[str] = Field(
        None, alias="meetingid", description="网络研讨会ID"
    )
    meeting_code: Optional[str] = Field(None, description="网络研讨会的会议号")
    start_time: Optional[str] = Field(None, description="会议开始时间戳（单位秒）")
    end_time: Optional[str] = Field(None, description="会议结束时间戳（单位秒）")
    admission_type: Optional[int] = Field(None, description="观众观看限制类型：")
    password: Optional[str] = Field(None, description="观众观看密码（4~6位数字）")
    audience_join_link: Optional[str] = Field(None, description="观众入会链接")
    guest_join_link: Optional[str] = Field(None, description="嘉宾入会链接")
    manual_check_link: Optional[str] = Field(None, description="人工审核链接")
    manual_check_password: Optional[str] = Field(None, description="人工审核密码")


class GetBody(TypedDict, total=False):
    """获取网络研讨会详情的 JSON 业务字段.

    Attributes:
        meeting_id: 研讨会 ID，和会议号至少提供一项，同时传入时优先使用此 ID，协议字段 meetingid。
        meeting_code: 研讨会会议号。未传 meeting_id 时必填。
    """

    meeting_id: Annotated[str, Field(alias="meetingid")]
    meeting_code: str


class GetResponse(StatusResponse):
    """获取网络研讨会详情的返回字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid。
        title: 网络研讨会主题。
        sponsor: 主办方名称。
        start_time: 会议开始时间戳（单位秒）。
        end_time: 会议结束时间戳（单位秒）。
        admission_type: 观众观看限制类型：。
        hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。
        password: 观众观看密码（4~6位数字）。
        cover_url: 封面图片 URL，图片仅支持 PNG 和 JPEG 格式，分辨率需大于640360，推荐使用1280720的高清图片，文件需控制在5MB 以内。
        description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。
        enable_guest_invite_link: 是否开启通过邀请链接自动成为嘉宾：。
        audience_join_link: 观众入会链接。
        guest_join_link: 嘉宾入会链接。
        media_setting: 媒体参数配置。
        enable_qa: 是否开启问答：。
        manual_check_link: 人工审核链接。
        manual_check_password: 人工审核密码。
        activity_page: 活动页开启配置：。
        display_number_of_attendees: 活动页展示已报名或已预约人数：。
        playback_for_audience: 允许观众观看回放。
        playback_url: 回放地址。
        preparation_mode: 是否开启准备模式：。
        warm_up_picture: 暖场图片地址。
        warm_up_video: 暖场视频地址。
        allow_attendees_invite_others: 允许参会者在暖场中邀请成员。
        subject: 网络研讨会主题。
        meeting_code: 网络研讨会会议号。
        status: 当前会议状态。
    """

    meeting_id: Optional[str] = Field(
        None, alias="meetingid", description="网络研讨会ID"
    )
    title: Optional[str] = Field(None, description="title")
    sponsor: Optional[str] = Field(None, description="主办方名称")
    start_time: Optional[str] = Field(None, description="会议开始时间戳（单位秒）")
    end_time: Optional[str] = Field(None, description="会议结束时间戳（单位秒）")
    admission_type: Optional[int] = Field(None, description="观众观看限制类型：")
    hosts: Optional[list[JSONObject]] = Field(
        None, description="主持人的成员 ID，默认为网络研讨会管理员admin_userid"
    )
    password: Optional[str] = Field(None, description="观众观看密码（4~6位数字）")
    cover_url: Optional[str] = Field(
        None,
        description="封面图片 URL，图片仅支持 PNG 和 JPEG 格式，分辨率需大于640360，推荐使用1280720的高清图片，文件需控制在5MB 以内",
    )
    description: Optional[str] = Field(
        None, description="网络研讨会描述详情，仅支持纯文本，1~5000位字符长度"
    )
    enable_guest_invite_link: Optional[bool] = Field(
        None, description="是否开启通过邀请链接自动成为嘉宾："
    )
    audience_join_link: Optional[str] = Field(None, description="观众入会链接")
    guest_join_link: Optional[str] = Field(None, description="嘉宾入会链接")
    media_setting: Optional[JSONObject] = Field(None, description="媒体参数配置")
    enable_qa: Optional[bool] = Field(None, description="是否开启问答：")
    manual_check_link: Optional[str] = Field(None, description="人工审核链接")
    manual_check_password: Optional[str] = Field(None, description="人工审核密码")
    activity_page: Optional[bool] = Field(None, description="活动页开启配置：")
    display_number_of_attendees: Optional[Union[StrictInt, str]] = Field(
        None, description="活动页展示已报名或已预约人数："
    )
    playback_for_audience: Optional[bool] = Field(None, description="允许观众观看回放")
    playback_url: Optional[str] = Field(None, description="回放地址")
    preparation_mode: Optional[bool] = Field(None, description="是否开启准备模式：")
    warm_up_picture: Optional[str] = Field(None, description="暖场图片地址")
    warm_up_video: Optional[str] = Field(None, description="暖场视频地址")
    allow_attendees_invite_others: Optional[bool] = Field(
        None, description="允许参会者在暖场中邀请成员"
    )
    subject: Optional[str] = Field(None, description="网络研讨会主题")
    meeting_code: Optional[str] = Field(None, description="网络研讨会会议号")
    status: Optional[str] = Field(None, description="当前会议状态")


class ListGuestBody(TypedDict, total=False):
    """获取网络研讨会嘉宾列表的 JSON 业务字段.

    Attributes:
        meeting_id: 研讨会 ID，和会议号至少提供一项，同时传入时优先使用此 ID，协议字段 meetingid。
        meeting_code: 研讨会会议号。未传 meeting_id 时必填。
    """

    meeting_id: Annotated[str, Field(alias="meetingid")]
    meeting_code: str


class ListGuestResponse(StatusResponse):
    """获取网络研讨会嘉宾列表的返回字段.

    Attributes:
        guests: 网络研讨会嘉宾列表。
    """

    guests: Optional[list[JSONObject]] = Field(None, description="网络研讨会嘉宾列表")


class UpdateBody(TypedDict, total=False):
    """修改网络研讨会的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        title: 网络研讨会主题（1~255位字符长度），必填。
        sponsor: 主办方名称（1~40位字符长度）。
        start_time: 会议开始时间戳（单位秒），不能少于当前时间戳半小时以上，必填。
        end_time: 会议结束时间戳（单位秒），必填。
        admission_type: 观众观看条件，0 公开，1 须报名，2 须输入密码，必填。
        hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。 注意：修改时传入，则会覆盖原有设置。
        password: 观众观看密码（4~6位数字），当 admission_type = 2 时必传，且仅当 admission_type = 2 时才生效。
        cover_url: 网络研讨会封面地址。
        description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。该参数需要开启活动页配置（activity_page）。
        enable_guest_invite_link: 是否允许通过邀请链接自动成为嘉宾，默认 False。
        media_setting: 媒体参数配置列表。
        enable_qa: 是否开启问答，默认 True。
        sensitive_words: 聊天敏感词，包含敏感词的观众公共聊天将不会出现在您的会议中，最多可添加50个敏感词，单个敏感词限制10个中文字符长度。
        enable_manual_check: 是否开启人工审核，默认 False。
        activity_page: 是否开启活动页，默认 True。
        display_number_of_attendees: 启用 activity_page 后，传 1 显示已报名或已预约人数（默认），传 0 隐藏。
        playback_for_audience: 是否允许观众观看回放，必填。开启时须将 auto_record_type 设为 "cloud"。
        preparation_mode: 是否开启准备模式。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    title: Required[str]
    sponsor: str
    start_time: Required[Annotated[str, Field(pattern=r"^[0-9]+$")]]
    end_time: Required[Annotated[str, Field(pattern=r"^[0-9]+$")]]
    admission_type: Required[IntOption[Literal[0, 1, 2]]]
    hosts: list[MeetingUser]
    password: Annotated[str, Field(pattern=r"^[0-9]{4,6}$")]
    cover_url: str
    description: str
    enable_guest_invite_link: bool
    media_setting: list[WebinarMedia]
    enable_qa: bool
    sensitive_words: list[str]
    enable_manual_check: bool
    activity_page: bool
    display_number_of_attendees: UInt32
    playback_for_audience: Required[bool]
    preparation_mode: bool


class UpdateGuestListBody(TypedDict, total=False):
    """更新网络研讨会嘉宾列表的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        guests: 网络研讨会嘉宾列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    guests: Required[list[WebinarGuest]]


class UpdateWarmUpBody(TypedDict, total=False):
    """管理网络研讨会暖场配置的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        warm_up_picture: 会前预热图片。
        warm_up_video: 会前预热视频。
        allow_attendees_invite_others: 是否允许参会者在暖场中邀请其他人，默认 True。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    warm_up_picture: str
    warm_up_video: str
    allow_attendees_invite_others: bool


def _check_webinar(body: Mapping[str, Any]) -> None:
    """检查网络研讨会的观看密码和云录制设置.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    if int(body["end_time"]) <= int(body["start_time"]):
        raise ValueError("end_time must be later than start_time")
    if body["admission_type"] == 2 and not body.get("password"):
        raise ValueError("Password required for admission type 2")
    if body["playback_for_audience"]:
        settings = body.get("media_setting", [])
        if isinstance(settings, dict):
            settings = [settings]
        if not any(item.get("auto_record_type") == "cloud" for item in settings):
            raise ValueError("Audience playback requires cloud recording")
