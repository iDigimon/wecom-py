"""企业微信 message 接口."""

from typing import Optional

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.message import (
    RecallBody,
    SendBody,
    SendResponse,
    UpdateTemplateCardBody,
    UpdateTemplateCardResponse,
)
from ..models.query import MessageDebugParams
from . import WorkAPI


class MessageAPI(WorkAPI):
    """企业微信 message 资源."""

    def recall(self, **fields: Unpack[RecallBody]) -> StatusResponse:
        """接口英文名：recall.

        该接口用于撤回应用消息。

        https://developer.work.weixin.qq.com/document/path/94867

        Args:
            **fields: RecallBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 msg_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/message/recall",
            json=self._checked_body(RecallBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def send(
        self, *, debug: Optional[int] = None, **fields: Unpack[SendBody]
    ) -> SendResponse:
        """接口英文名：send.

        该接口用于向指定成员、部门或标签发送应用消息。

        须提供应用 ID、消息类型、对应内容，并至少提供 to_user、to_party、to_tag 中的一项。

        https://developer.work.weixin.qq.com/document/path/90236

        Args:
            debug: 传 1 开启接口调试，可从错误响应获取额外的排查信息。
            **fields: SendBody 字段，须提供应用 ID、消息类型、对应内容和至少一种接收对象。

        Returns:
            SendResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        message_type = fields.get("msg_type", fields.get("msgtype"))
        recipients = ("to_user", "to_party", "to_tag")
        payload = self._checked_body(
            SendBody,
            fields,
            required=(message_type,) if isinstance(message_type, str) else (),
            any_of=recipients,
        )
        return self._request(
            "POST",
            "/cgi-bin/message/send",
            params=MessageDebugParams(debug=debug).to_payload(),
            json=payload,
            result_processor=response_parser(SendResponse),
        )

    def update_template_card(
        self, **fields: Unpack[UpdateTemplateCardBody]
    ) -> UpdateTemplateCardResponse:
        """接口英文名：update_template_card.

        该接口用于更新模版卡片消息。

        button 和 template_card 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/94888

        Args:
            **fields: UpdateTemplateCardBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id、response_code。

        Returns:
            UpdateTemplateCardResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/message/update_template_card",
            json=self._checked_body(
                UpdateTemplateCardBody, fields, any_of=("button", "template_card")
            ),
            result_processor=response_parser(UpdateTemplateCardResponse),
        )
