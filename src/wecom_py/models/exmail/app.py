"""企业微信 exmail.app 数据模型."""

from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject
from ...core.models import StatusResponse as StatusResponse


class ComposeSendBody(TypedDict, total=False):
    """发送普通邮件的 JSON 业务字段.

    Attributes:
        to: 收件人，to.emails 和 to.userids 至少传一个，必填。
        cc: 抄送。
        bcc: 密送。
        subject: 标题，必填。
        content: 内容，必填。
        attachment_list: 附件相关。
        enable_id_trans: 是否开启标识转换。
        meeting: 邮件附带的会议资料。
        schedule: 邮件附带的日程资料。
        content_type: 内容类型 html，text（默认是html）。
    """

    to: Required[JSONObject]
    cc: JSONObject
    bcc: JSONObject
    subject: Required[str]
    content: Required[str]
    attachment_list: list[JSONObject]
    enable_id_trans: int
    meeting: JSONObject
    schedule: JSONObject
    content_type: str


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

    begin_time: Required[int]
    end_time: Required[int]
    cursor: str
    limit: int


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
