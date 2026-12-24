"""企业微信 exmail.app 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import AfterValidator, Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, IntOption, JSONObject, RequestFields, UInt32
from ...core.models import StatusResponse as StatusResponse


class MailMeetingOptions(RequestFields, total=False):
    """会议邮件的入会设置.

    Attributes:
        password: 四至六位数字的入会密码。
        auto_record: 0 关闭，1 本地录制，2 云录制。
        enable_waiting_room: 是否启用等候室。
        allow_enter_before_host: 是否允许提前入会。
        enter_restraint: 0 所有人，2 仅企业内部。
        enable_screen_watermark: 是否启用屏幕水印。
        enable_enter_mute: 入会静音设置。
        remind_scope: 1 不提醒，2 仅主持人，3 所有人。
    """

    password: str
    auto_record: IntOption[Literal[0, 1, 2]]
    enable_waiting_room: bool
    allow_enter_before_host: bool
    enter_restraint: IntOption[Literal[0, 2]]
    enable_screen_watermark: bool
    enable_enter_mute: IntOption[Literal[0, 1, 2]]
    remind_scope: IntOption[Literal[1, 2, 3]]


class MailRecipients(RequestFields, total=False):
    """邮件接收对象.

    Attributes:
        emails: 邮箱地址列表。
        userids: 企业成员 UserID 列表。
    """

    emails: list[str]
    userids: list[str]


class MailMeeting(RequestFields, total=False):
    """邮件附带的会议.

    Attributes:
        hosts: 主持人，最多十名，使用 userids。
        meeting_admins: 必填。指定一名同企业的会议管理员。
        option: 入会设置。
    """

    hosts: MailRecipients
    meeting_admins: Required[MailRecipients]
    option: MailMeetingOptions


class MailAttachment(RequestFields, total=False):
    """邮件附件.

    Attributes:
        file_name: 必填。文件名。
        content: 必填。文件内容的 Base64 编码。
    """

    file_name: Required[str]
    content: Required[str]


class MailReminder(RequestFields, total=False):
    """邮件日程提醒.

    Attributes:
        is_remind: 是否提醒。
        remind_before_event_mins: 提前提醒的分钟数。
        is_repeat: 是否重复。
        repeat_type: 重复类型。
        repeat_interval: 重复间隔。
        repeat_day_of_week: 每周重复日。
        repeat_day_of_month: 每月重复日。
        repeat_until: 结束重复的时间戳。
        timezone: 时区。
    """

    is_remind: BinaryFlag
    remind_before_event_mins: int
    is_repeat: BinaryFlag
    repeat_type: int
    repeat_interval: int
    repeat_day_of_week: list[int]
    repeat_day_of_month: list[int]
    repeat_until: int
    timezone: int


class MailSchedule(RequestFields, total=False):
    """邮件日程邀请.

    Attributes:
        method: 邀请操作。
        location: 日程地点。
        start_time: 开始时间戳。
        end_time: 结束时间戳。
        reminders: 提醒及重复规则。
    """

    method: str
    location: str
    start_time: int
    end_time: int
    reminders: MailReminder


def _check_recipients(to: MailRecipients) -> MailRecipients:
    """确认邮件至少有一位收件人.

    Args:
        to: 主送对象。

    Returns:
        已指定邮箱或企业成员的收件人信息。

    Raises:
        ValueError: 邮箱和成员列表均为空或未提供。
    """
    if not (to.get("emails") or to.get("userids")):
        raise ValueError("Provide to.emails or to.userids")
    return to


class ComposeSendBody(TypedDict, total=False):
    """发送普通邮件的 JSON 业务字段.

    Attributes:
        to: 收件人，to.emails 和 to.userids 至少传一个，必填。
        cc: 抄送。
        bcc: 密送。
        subject: 邮件主题，必填。
        content: 邮件正文，格式由 content_type 指定，必填。
        attachment_list: 附件相关。
        enable_id_trans: 第三方应用可传 1 转译主题、正文和附件名中的 ID，默认 0。
        meeting: 邮件附带的会议资料。
        schedule: 邮件附带的日程资料。
        content_type: 正文格式，"html" 为 HTML（默认），"text" 为纯文本。
    """

    to: Required[Annotated[MailRecipients, AfterValidator(_check_recipients)]]
    cc: MailRecipients
    bcc: MailRecipients
    subject: Required[str]
    content: Required[str]
    attachment_list: list[MailAttachment]
    enable_id_trans: BinaryFlag
    meeting: MailMeeting
    schedule: MailSchedule
    content_type: Literal["html", "text"]


class GetEmailAliasResponse(StatusResponse):
    """查询应用邮箱账号的返回字段.

    Attributes:
        email: 当前发信账号的主邮箱地址，发邮件将会以此邮箱地址为发件人。
        alias_list: 别名邮箱地址列表，能作为收件人收邮件。
    """

    email: Optional[str] = Field(
        None, description="当前发信账号的主邮箱地址，发邮件将会以此邮箱地址为发件人"
    )
    alias_list: Optional[list[str]] = Field(
        None, description="别名邮箱地址列表，能作为收件人收邮件"
    )


class GetMailListBody(TypedDict, total=False):
    """获取收件箱邮件列表的 JSON 业务字段.

    Attributes:
        begin_time: 开始时间，unix时间戳，必填。
        end_time: 结束时间，unix时间戳，必填。
        cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
        limit: 期望请求的数据量，默认值为100，最大值为1000。
    """

    begin_time: Required[UInt32]
    end_time: Required[UInt32]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=1000)]


class GetMailListResponse(StatusResponse):
    """获取收件箱邮件列表的返回字段.

    Attributes:
        next_cursor: 应用邮箱账号中邮件未读数。
        has_more: 是否还有更多数据。
        mail_list: 邮件列表。
    """

    next_cursor: Optional[str] = Field(None, description="应用邮箱账号中邮件未读数")
    has_more: Optional[int] = Field(None, description="是否还有更多数据")
    mail_list: Optional[list[JSONObject]] = Field(None, description="邮件列表")


class ReadMailBody(TypedDict, total=False):
    """获取邮件内容的 JSON 业务字段.

    Attributes:
        mail_id: 邮件id，必填。
    """

    mail_id: Required[str]


class ReadMailResponse(StatusResponse):
    """获取邮件内容的返回字段.

    Attributes:
        mail_data: 邮件eml内容。
    """

    mail_data: Optional[str] = Field(None, description="邮件eml内容")


class UpdateEmailAliasBody(TypedDict, total=False):
    """更新应用邮箱账号的 JSON 业务字段.

    Attributes:
        new_email: 修改后的应用邮箱账号，必填。
    """

    new_email: Required[str]
