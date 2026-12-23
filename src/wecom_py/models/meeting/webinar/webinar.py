"""企业微信 meeting.webinar.webinar 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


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
        admission_type: 观众观看限制类型：0：公开1：报名2：密码，必填。
        hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。 **注意：**修改时传入，则会覆盖原有设置。详见HostInfo 。
        password: 观众观看密码（4~6位数字），当 admission_type = 2 时必传，且仅当 admission_type = 2 时才生效。
        cover_url: 网络研讨会封面地址。
        description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。该参数需要开启活动页配置（activity_page）。
        enable_guest_invite_link: 是否开启通过邀请链接自动成为嘉宾：true：开启false：不开启，默认 false。
        media_setting: 媒体参数配置。详见MediaSetting。
        enable_qa: 是否开启问答：true：开启false：不开启，默认 true。
        sensitive_words: 聊天敏感词，包含敏感词的观众公共聊天将不会出现在您的会议中，最多可添加50个敏感词，单个敏感词限制10个中文字符长度。
        enable_manual_check: 是否开启人工审核：true：开启false：不开启，默认 false。
        activity_page: 活动页开启配置：true：开启活动页，默认开启。false：不开启活动页。查询时返回默认值true。
        display_number_of_attendees: 活动页展示已报名或已预约人数：0：不展示1：展示，默认开启。该参数需要开启活动页配置（activity_page）。
        playback_for_audience: 允许观众观看回放。true：允许false：不允许，默认值为 false开启本选项时必须开启云录制，即 auto_record_type 的值必须为 cloud。
        preparation_mode: 是否开启准备模式：true：开启false：关闭。
    """

    admin_user_id: Required[Annotated[str, Field(alias="admin_userid")]]
    title: Required[str]
    sponsor: str
    start_time: Required[str]
    end_time: Required[str]
    admission_type: Required[int]
    hosts: list[JSONObject]
    password: str
    cover_url: str
    description: str
    enable_guest_invite_link: bool
    media_setting: JSONObject
    enable_qa: bool
    sensitive_words: list[str]
    enable_manual_check: bool
    activity_page: bool
    display_number_of_attendees: int
    playback_for_audience: bool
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
        meeting_id: 网络研讨会ID，meetingid 和 meeting_code 二者必须送一个，二者都送时以 meetingid 为准，协议字段 meetingid。
        meeting_code: 网络研讨会的会议号，meetingid 和 meeting_code 二者必须送一个，二者都送时以 meetingid 为准。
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
    """

    meeting_id: Optional[str] = Field(
        None, alias="meetingid", description="网络研讨会ID"
    )
    title: JSONValue = Field(None, description="title")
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
    display_number_of_attendees: JSONValue = Field(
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


class ListGuestBody(TypedDict, total=False):
    """获取网络研讨会嘉宾列表的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID。meetingid 和 meeting_code 二者必须送一个，二者都送时以 meeing_id 为准，协议字段 meetingid。
        meeting_code: 网络研讨会的会议号。meetingid 和 meeting_code 二者必须送一个，二者都送时以 meeing_id 为准。
    """

    meeting_id: Annotated[str, Field(alias="meetingid")]
    meeting_code: str


class ListGuestResponse(StatusResponse):
    """获取网络研讨会嘉宾列表的返回字段.

    Attributes:
        guests: 网络研讨会嘉宾列表。
    """

    guests: JSONValue = Field(None, description="网络研讨会嘉宾列表")


class UpdateBody(TypedDict, total=False):
    """修改网络研讨会的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        title: 网络研讨会主题（1~255位字符长度），必填。
        sponsor: 主办方名称（1~40位字符长度）。
        start_time: 会议开始时间戳（单位秒），不能少于当前时间戳半小时以上，必填。
        end_time: 会议结束时间戳（单位秒），必填。
        admission_type: 观众观看限制类型：0：公开1：报名2：密码，必填。
        hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。 **注意：**修改时传入，则会覆盖原有设置。详见HostInfo 。
        password: 观众观看密码（4~6位数字），当 admission_type = 2 时必传，且仅当 admission_type = 2 时才生效。
        cover_url: 网络研讨会封面地址。
        description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。该参数需要开启活动页配置（activity_page）。
        enable_guest_invite_link: 是否开启通过邀请链接自动成为嘉宾：true：开启false：不开启，默认 false。
        media_setting: 媒体参数配置。详见MediaSetting。
        enable_qa: 是否开启问答：true：开启false：不开启，默认 true。
        sensitive_words: 聊天敏感词，包含敏感词的观众公共聊天将不会出现在您的会议中，最多可添加50个敏感词，单个敏感词限制10个中文字符长度。
        enable_manual_check: 是否开启人工审核：true：开启false：不开启，默认 false。
        activity_page: 活动页开启配置：true：开启活动页，默认开启。false：不开启活动页。查询时返回默认值true。
        display_number_of_attendees: 活动页展示已报名或已预约人数：0：不展示1：展示，默认开启。该参数需要开启活动页配置（activity_page）。
        playback_for_audience: 允许观众观看回放。true：允许false：不允许，默认值为 false开启本选项时必须开启云录制，即 auto_record_type 的值必须为 cloud。
        preparation_mode: 是否开启准备模式：true：开启false：关闭。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    title: Required[str]
    sponsor: str
    start_time: Required[str]
    end_time: Required[str]
    admission_type: Required[int]
    hosts: list[JSONObject]
    password: str
    cover_url: str
    description: str
    enable_guest_invite_link: bool
    media_setting: JSONObject
    enable_qa: bool
    sensitive_words: list[str]
    enable_manual_check: bool
    activity_page: bool
    display_number_of_attendees: int
    playback_for_audience: bool
    preparation_mode: bool


class UpdateGuestListBody(TypedDict, total=False):
    """更新网络研讨会嘉宾列表的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        guests: 网络研讨会嘉宾列表。详见GuestInfo，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    guests: Required[list[JSONObject]]


class UpdateWarmUpBody(TypedDict, total=False):
    """管理网络研讨会暖场配置的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        warm_up_picture: 会前预热图片。
        warm_up_video: 会前预热视频。
        allow_attendees_invite_others: 允许参会者在暖场中邀请成员。true：允许，默认允许false：不允许。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    warm_up_picture: str
    warm_up_video: str
    allow_attendees_invite_others: bool
