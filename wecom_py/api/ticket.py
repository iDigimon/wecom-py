"""企业及应用签名票据接口."""

from typing import Literal

from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.query import TicketTypeParams
from ..models.ticket import GetJsApiTicketResponse, GetResponse
from . import WorkAPI


class TicketAPI(WorkAPI):
    """获取企业及应用签名票据."""

    @renamed_keywords(type="ticket_type")
    def get(self, *, ticket_type: Literal["agent_config", "wx_card"]) -> GetResponse:
        """接口英文名：get.

        该接口用于按类型获取应用 JS-SDK 或微信卡券签名票据。

        https://developer.work.weixin.qq.com/document/path/90506

        Args:
            ticket_type: agent_config 用于应用 JS-SDK 签名，wx_card 用于卡券签名。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/ticket/get",
            allow_retry=True,
            params=TicketTypeParams(ticket_type=ticket_type).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_js_api_ticket(self) -> GetJsApiTicketResponse:
        """接口英文名：get_jsapi_ticket.

        该接口用于获取企业的 JS-SDK 签名票据。

        https://developer.work.weixin.qq.com/document/path/90506

        Returns:
            GetJsApiTicketResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/get_jsapi_ticket",
            allow_retry=True,
            result_processor=response_parser(GetJsApiTicketResponse),
        )
