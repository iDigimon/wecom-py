"""企业微信 exmail.account 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.exmail.account import ActEmailBody
from .. import WorkAPI


class AccountAPI(WorkAPI):
    """企业微信 exmail.account 资源."""

    def act_email(self, **fields: Unpack[ActEmailBody]) -> StatusResponse:
        """接口英文名：act_email.

        该接口用于禁用/启用邮箱账号。

        user_id 和 public_email_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/95512

        Args:
            **fields: ActEmailBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                type: 必填。1启用，2禁用。
                user_id: 成员标识，协议字段 userid。
                public_email_id: 业务邮箱ID,userid与publicemail_id至少应该传一项，同时传则只操作userid，
                    协议字段 publicemail_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/account/act_email",
            json=self._checked_body(
                ActEmailBody, fields, any_of=("user_id", "public_email_id")
            ),
            result_processor=response_parser(StatusResponse),
        )
