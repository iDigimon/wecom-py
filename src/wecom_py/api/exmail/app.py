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

        该接口用于发送普通邮件。

        https://developer.work.weixin.qq.com/document/path/97445

        Args:
            **fields: ComposeSendBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 to、subject、content。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/app/compose_send",
            json=self._checked_body(ComposeSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_email_alias(self, **fields: JSONValue) -> GetEmailAliasResponse:
        """接口英文名：get_email_alias.

        该接口用于查询应用邮箱账号。

        https://developer.work.weixin.qq.com/document/path/97991

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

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
            **fields: GetMailListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 begin_time、end_time。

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
            **fields: ReadMailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mail_id。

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
            **fields: UpdateEmailAliasBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 new_email。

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
