"""企业微信 exmail.app 接口."""

from typing_extensions import Unpack

from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.responses import response_parser
from ...models.exmail.app import (
    ComposeSendBody,
    GetEmailAliasResponse,
    GetMailListBody,
    GetMailListResponse,
    ReadMailBody,
    ReadMailResponse,
    UpdateEmailAliasBody,
)
from .. import WorkAPI


class AppAPI(WorkAPI):
    """企业微信 exmail.app 资源."""

    def compose_send(self, **fields: Unpack[ComposeSendBody]) -> StatusResponse:
        """接口英文名：compose_send.

        该接口用于发送普通邮件、日程邮件或会议邮件。

        to 中的 emails 和 userids 至少提供一项。提供 meeting 时须同时提供 schedule。

        https://developer.work.weixin.qq.com/document/path/97445
        https://developer.work.weixin.qq.com/document/path/97854
        https://developer.work.weixin.qq.com/document/path/97855

        Args:
            **fields: ComposeSendBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                to: 必填。收件人，to.emails 和 to.userids 至少传一个。可传 emails、userids。
                subject: 必填。邮件主题。
                content: 必填。邮件正文，格式由 content_type 指定。
                cc: 抄送。可传 emails、userids。
                bcc: 密送。可传 emails、userids。
                attachment_list: 附件相关。每项须含 file_name、content。
                enable_id_trans: 第三方应用可传 1 转译主题、正文和附件名中的 ID，默认 0。
                meeting: 邮件附带的会议资料。须含 meeting_admins。
                schedule: 邮件附带的日程资料。可传 method、location、start_time 等。
                content_type: 正文格式，"html" 为 HTML（默认），"text" 为纯文本。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/app/compose_send",
            json=self._checked_body(
                ComposeSendBody,
                fields,
                required=("schedule",) if "meeting" in fields else (),
            ),
            result_processor=response_parser(StatusResponse),
        )

    def get_email_alias(self, **fields: JSONValue) -> GetEmailAliasResponse:
        """接口英文名：get_email_alias.

        该接口用于查询应用邮箱账号。

        https://developer.work.weixin.qq.com/document/path/97991

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetEmailAliasResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/app/get_email_alias",
            json=validate_json_object(fields),
            result_processor=response_parser(GetEmailAliasResponse),
        )

    def get_mail_list(self, **fields: Unpack[GetMailListBody]) -> GetMailListResponse:
        """接口英文名：get_mail_list.

        该接口用于获取收件箱邮件列表。

        https://developer.work.weixin.qq.com/document/path/97369

        Args:
            **fields: GetMailListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                begin_time: 必填。开始时间，unix时间戳。
                end_time: 必填。结束时间，unix时间戳。
                cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
                limit: 期望请求的数据量，默认值为100，最大值为1000。

        Returns:
            GetMailListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/app/get_mail_list",
            json=self._checked_body(GetMailListBody, fields),
            result_processor=response_parser(GetMailListResponse),
        )

    def read_mail(self, **fields: Unpack[ReadMailBody]) -> ReadMailResponse:
        """接口英文名：read_mail.

        该接口用于获取邮件内容。

        https://developer.work.weixin.qq.com/document/path/97979

        Args:
            **fields: ReadMailBody 定义的关键字参数。
                mail_id: 必填。邮件id。

        Returns:
            ReadMailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/app/read_mail",
            json=self._checked_body(ReadMailBody, fields),
            result_processor=response_parser(ReadMailResponse),
        )

    def update_email_alias(
        self, **fields: Unpack[UpdateEmailAliasBody]
    ) -> StatusResponse:
        """接口英文名：update_email_alias.

        该接口用于更新应用邮箱账号。

        https://developer.work.weixin.qq.com/document/path/97373

        Args:
            **fields: UpdateEmailAliasBody 定义的关键字参数。
                new_email: 必填。修改后的应用邮箱账号。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/app/update_email_alias",
            json=self._checked_body(UpdateEmailAliasBody, fields),
            result_processor=response_parser(StatusResponse),
        )
