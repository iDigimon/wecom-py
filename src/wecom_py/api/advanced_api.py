"""企业微信 advanced_api 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.advanced_api import (
    CancelOrderBody,
    CreateOrderBody,
    CreateOrderResponse,
    GetCorpBuyInfoBody,
    GetCorpBuyInfoResponse,
    GetOrderBody,
    GetOrderResponse,
    ListOrderBody,
    ListOrderResponse,
    SubmitPayBody,
)
from . import WorkAPI


class AdvancedApiAPI(WorkAPI):
    """企业微信 advanced_api 资源."""

    def cancel_order(self, **fields: Unpack[CancelOrderBody]) -> StatusResponse:
        """接口英文名：cancel_order.

        该接口用于取消订单。

        https://developer.work.weixin.qq.com/document/path/100298

        Args:
            **fields: CancelOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 order_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/cancel_order",
            json=self._checked_body(CancelOrderBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def create_order(self, **fields: Unpack[CreateOrderBody]) -> CreateOrderResponse:
        """接口英文名：create_order.

        该接口用于为企业下单购买高级接口。

        https://developer.work.weixin.qq.com/document/path/100297

        Args:
            **fields: CreateOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 custom_corp_id、buyer_user_id。

        Returns:
            CreateOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/create_order",
            json=self._checked_body(CreateOrderBody, fields),
            credential="provider",
            result_processor=response_parser(CreateOrderResponse),
        )

    def get_corp_buy_info(
        self, **fields: Unpack[GetCorpBuyInfoBody]
    ) -> GetCorpBuyInfoResponse:
        """接口英文名：get_corp_buy_info.

        该接口用于获取企业已购信息。

        https://developer.work.weixin.qq.com/document/path/100302

        Args:
            **fields: GetCorpBuyInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 advanced_api_type、custom_corp_id。

        Returns:
            GetCorpBuyInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/get_corp_buy_info",
            json=self._checked_body(GetCorpBuyInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetCorpBuyInfoResponse),
        )

    def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于获取订单详情。

        https://developer.work.weixin.qq.com/document/path/100301

        Args:
            **fields: GetOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 order_id。

        Returns:
            GetOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/get_order",
            json=self._checked_body(GetOrderBody, fields),
            credential="provider",
            result_processor=response_parser(GetOrderResponse),
        )

    def list_order(self, **fields: Unpack[ListOrderBody]) -> ListOrderResponse:
        """接口英文名：list_order.

        该接口用于获取订单列表。

        https://developer.work.weixin.qq.com/document/path/100300

        Args:
            **fields: ListOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 advanced_api_type。

        Returns:
            ListOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/list_order",
            json=self._checked_body(ListOrderBody, fields),
            credential="provider",
            result_processor=response_parser(ListOrderResponse),
        )

    def submit_pay(self, **fields: Unpack[SubmitPayBody]) -> StatusResponse:
        """接口英文名：submit_pay.

        该接口用于使用余额支付订单。

        https://developer.work.weixin.qq.com/document/path/100299

        Args:
            **fields: SubmitPayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 payer_user_id、order_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/submit_pay",
            json=self._checked_body(SubmitPayBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )
