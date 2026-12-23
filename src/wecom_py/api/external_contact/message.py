"""企业微信 external_contact.message 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.external_contact.message import (
    SendBody,
    SendResponse,
)
from .. import WorkAPI


class MessageAPI(WorkAPI):
    """企业微信 external_contact.message 资源."""

    def send(self, **fields: Unpack[SendBody]) -> SendResponse:
        """接口英文名：send.

        该接口用于发送「学校通知」。

        https://developer.work.weixin.qq.com/document/path/91609

        Args:
            **fields: SendBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            SendResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/message/send",
            json=self._checked_body(SendBody, fields),
            result_processor=response_parser(SendResponse),
        )
