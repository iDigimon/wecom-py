"""企业微信 exmail.mail 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.exmail.mail import (
    GetNewCountBody,
    GetNewCountResponse,
)
from .. import WorkAPI


class MailAPI(WorkAPI):
    """企业微信 exmail.mail 资源."""

    def get_new_count(self, **fields: Unpack[GetNewCountBody]) -> GetNewCountResponse:
        """接口英文名：get_newcount.

        该接口用于获取邮件未读数。

        https://developer.work.weixin.qq.com/document/path/95514

        Args:
            **fields: GetNewCountBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。

        Returns:
            GetNewCountResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/mail/get_newcount",
            json=self._checked_body(GetNewCountBody, fields),
            result_processor=response_parser(GetNewCountResponse),
        )
