"""企业微信 pay_tool 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import JSONValue, StatusResponse
from ..core.request import renamed_keywords, validate_request
from ..core.responses import response_parser
from ..models.pay_tool import (
    GetInvoiceListBody,
    GetInvoiceListResponse,
    GetOrderDetailResponse,
    GetOrderListBody,
    GetOrderListResponse,
    MarkInvoiceStatusRequestBody,
    OpenOrderBody,
    OpenOrderResponse,
    OrderIdBody,
)
from . import WorkAPI


class PayToolAPI(WorkAPI):
    """企业微信 pay_tool 资源."""

    def close_order(self, **fields: Unpack[OrderIdBody]) -> StatusResponse:
        """接口英文名：close_order.

        该接口用于取消收款订单。

        须为服务商客户端配置 pay_key，签名由客户端计算。

        https://developer.work.weixin.qq.com/document/path/98046

        Args:
            **fields: OrderIdBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/paytool/close_order",
            json=self.client._sign_order(self._checked_body(OrderIdBody, fields)),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def get_invoice_list(
        self, **fields: Unpack[GetInvoiceListBody]
    ) -> GetInvoiceListResponse:
        """接口英文名：get_invoice_list.

        该接口用于获取发票列表。

        start_time 和 end_time 必须成对提供。

        https://developer.work.weixin.qq.com/document/path/99436

        Args:
            **fields: GetInvoiceListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetInvoiceListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        if (fields.get("start_time") is None) != (fields.get("end_time") is None):
            raise ValueError("Provide start_time and end_time together")
        return self._request(
            "POST",
            "/cgi-bin/paytool/get_invoice_list",
            json=self._checked_body(GetInvoiceListBody, fields),
            credential="provider",
            result_processor=response_parser(GetInvoiceListResponse),
        )

    def get_order_detail(self, **fields: Unpack[OrderIdBody]) -> GetOrderDetailResponse:
        """接口英文名：get_order_detail.

        该接口用于获取收款订单详情。

        须为服务商客户端配置 pay_key，签名由客户端计算。

        https://developer.work.weixin.qq.com/document/path/98054

        Args:
            **fields: OrderIdBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetOrderDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/paytool/get_order_detail",
            json=self.client._sign_order(self._checked_body(OrderIdBody, fields)),
            credential="provider",
            result_processor=response_parser(GetOrderDetailResponse),
        )

    def get_order_list(
        self, **fields: Unpack[GetOrderListBody]
    ) -> GetOrderListResponse:
        """接口英文名：get_order_list.

        该接口用于获取收款订单列表。

        须为服务商客户端配置 pay_key，签名由客户端计算。

        https://developer.work.weixin.qq.com/document/path/98053

        Args:
            **fields: GetOrderListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 limit。

        Returns:
            GetOrderListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/paytool/get_order_list",
            json=self.client._sign_order(self._checked_body(GetOrderListBody, fields)),
            credential="provider",
            result_processor=response_parser(GetOrderListResponse),
        )

    @renamed_keywords(oper_userid="oper_user_id")
    @validate_request
    def mark_invoice_status(
        self,
        *,
        order_id: str,
        oper_user_id: str,
        invoice_status: int,
        invoice_note: str,
        **fields: JSONValue,
    ) -> StatusResponse:
        """接口英文名：mark_invoice_status.

        该接口用于标记订单的开票状态。

        https://developer.work.weixin.qq.com/document/path/99437

        Args:
            order_id: 订单号。
            oper_user_id: 有发票管理权限的操作人。
            invoice_status: 1 表示已寄纸质发票，2 表示已发电子发票，3 表示取消开票。
            invoice_note: 开票备注。
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/paytool/mark_invoice_status",
            json=self._checked_body(
                MarkInvoiceStatusRequestBody,
                {
                    "order_id": order_id,
                    "oper_user_id": oper_user_id,
                    "invoice_status": invoice_status,
                    "invoice_note": invoice_note,
                    **fields,
                },
            ),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def open_order(self, **fields: Unpack[OpenOrderBody]) -> OpenOrderResponse:
        """接口英文名：open_order.

        该接口用于创建收款订单。

        须为服务商客户端配置 pay_key，签名由客户端计算。

        https://developer.work.weixin.qq.com/document/path/98045

        Args:
            **fields: OpenOrderBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            OpenOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/paytool/open_order",
            json=self.client._sign_order(wire_body(OpenOrderBody, fields)),
            credential="provider",
            result_processor=response_parser(OpenOrderResponse),
        )
