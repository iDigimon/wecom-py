"""学生缴费与订单接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.school.payment import (
    GetPaymentResultBody,
    GetPaymentResultResponse,
    GetTradeBody,
    GetTradeResponse,
)
from .. import WorkAPI


class PaymentAPI(WorkAPI):
    """查询学生缴费结果和订单详情."""

    def get_payment_result(
        self, **fields: Unpack[GetPaymentResultBody]
    ) -> GetPaymentResultResponse:
        """接口英文名：get_payment_result.

        该接口用于获取学生付款结果。

        https://developer.work.weixin.qq.com/document/path/94470

        Args:
            **fields: GetPaymentResultBody 定义的关键字参数。
                payment_id: 必填。收款项目id，由jssdk的 或者小程序的返回。

        Returns:
            GetPaymentResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/get_payment_result",
            json=self._checked_body(GetPaymentResultBody, fields),
            result_processor=response_parser(GetPaymentResultResponse),
        )

    def get_trade(self, **fields: Unpack[GetTradeBody]) -> GetTradeResponse:
        """接口英文名：get_trade.

        该接口用于获取订单详情。

        https://developer.work.weixin.qq.com/document/path/94471

        Args:
            **fields: GetTradeBody 定义的关键字参数。
                payment_id: 必填。发起班级收款时返回的收款项目 ID。
                trade_no: 必填。查询学生付款结果时返回的订单号。

        Returns:
            GetTradeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/get_trade",
            json=self._checked_body(GetTradeBody, fields),
            result_processor=response_parser(GetTradeResponse),
        )
