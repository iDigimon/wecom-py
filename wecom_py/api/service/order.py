"""服务商订单、试用与账户余额接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.service.order import (
    GetAccountBalanceResponse,
    GetOrderBody,
    GetOrderListBody,
    GetOrderListResponse,
    GetOrderResponse,
    ProlongTryBody,
    ProlongTryResponse,
)
from .. import WorkAPI


class OrderAPI(WorkAPI):
    """管理服务商订单、试用与账户余额."""

    def get_account_balance(self) -> GetAccountBalanceResponse:
        """接口英文名：get_account_balance.

        该接口用于充值账户余额查询。

        https://developer.work.weixin.qq.com/document/path/100137

        Returns:
            GetAccountBalanceResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/service/get_account_balance",
            allow_retry=True,
            credential="provider",
            result_processor=response_parser(GetAccountBalanceResponse),
        )

    def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于获取订单详情。

        https://developer.work.weixin.qq.com/document/path/91909

        Args:
            **fields: GetOrderBody 定义的关键字参数。
                order_id: 必填。订单号，协议字段 orderid。

        Returns:
            GetOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_order",
            json=self._checked_body(GetOrderBody, fields),
            credential="suite",
            result_processor=response_parser(GetOrderResponse),
        )

    def get_order_list(
        self, **fields: Unpack[GetOrderListBody]
    ) -> GetOrderListResponse:
        """接口英文名：get_order_list.

        该接口用于获取订单列表。

        https://developer.work.weixin.qq.com/document/path/91910

        Args:
            **fields: GetOrderListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。起始时间，UNIX时间戳。
                end_time: 必填。终止时间，UNIX时间戳。
                test_mode: 指定拉取正式或测试授权的订单。默认值为0，其中 0-正式授权，1-测试授权。

        Returns:
            GetOrderListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_order_list",
            json=self._checked_body(GetOrderListBody, fields),
            credential="suite",
            result_processor=response_parser(GetOrderListResponse),
        )

    def prolong_try(self, **fields: Unpack[ProlongTryBody]) -> ProlongTryResponse:
        """接口英文名：prolong_try.

        该接口用于延长试用期。

        https://developer.work.weixin.qq.com/document/path/91913

        Args:
            **fields: ProlongTryBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                buyer_corp_id: 必填。购买方corpid，协议字段 buyer_corpid。
                prolong_days: 必填。延长天数。
                app_id: 仅旧套件需要填此参数，协议字段 appid。

        Returns:
            ProlongTryResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/prolong_try",
            json=self._checked_body(ProlongTryBody, fields),
            credential="suite",
            result_processor=response_parser(ProlongTryResponse),
        )
