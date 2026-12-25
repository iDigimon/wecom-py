"""企业微信 pay_tool 接口."""

from typing import Literal

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import IntOption, JSONValue, StatusResponse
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
    _check_order,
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
            **fields: OrderIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                order_id: 必填。订单号。
                nonce_str: 订单签名随机串。
                ts: 订单签名时间戳。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        client = self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/paytool/close_order",
            dedicated=True,
            json=client._sign_order(self._checked_body(OrderIdBody, fields)),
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
            **fields: GetInvoiceListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 开始时间, 申请时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
                end_time: 结束时间, 申请时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值100，默认值50。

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
            **fields: OrderIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                order_id: 必填。订单号。
                nonce_str: 订单签名随机串。
                ts: 订单签名时间戳。

        Returns:
            GetOrderDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        client = self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/paytool/get_order_detail",
            dedicated=True,
            json=client._sign_order(self._checked_body(OrderIdBody, fields)),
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
            **fields: GetOrderListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                limit: 必填。分页，预期请求的数据量，取值范围 1 ~ 2000。
                nonce_str: 订单签名随机串。
                ts: 订单签名时间戳。
                business_type: 订单业务类型。
                start_time: 起始时间。
                end_time: 结束时间。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用不填。

        Returns:
            GetOrderListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        client = self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/paytool/get_order_list",
            dedicated=True,
            json=client._sign_order(self._checked_body(GetOrderListBody, fields)),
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
        invoice_status: IntOption[Literal[1, 2, 3]],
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
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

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

        须为服务商客户端配置 pay_key，签名由客户端计算。商品明细须匹配业务类型，代开发订单须提供客户企业，服务商代付须提供收款凭证。

        https://developer.work.weixin.qq.com/document/path/98045

        Args:
            **fields: OpenOrderBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                business_type: 必填。订单业务类型。
                pay_type: 必填。支付方式取值范围：0-客户支付；1-服务商代支付；2-免支付。
                product_list: 必填。具体购买商品。可传 third_app、customized_app、promotion_case。
                nonce_str: 订单签名随机串。
                ts: 订单签名时间戳。
                custom_corp_id: 客户企业 ID，代开发应用必填，最多 64 字节，协议字段 custom_corpid。
                bank_receipt_media_id: 银行回单的素材标识。
                creator: 订单创建人的userid，设置的创建人需要有收银台收款的权限设置后，如果有「企业取消应用订单」、
                    「应用订单确认失败提醒」的消息会推送给创建人，如果没有设置，则消息默认推送给服务商所有超管。

        Returns:
            OpenOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        client = self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/paytool/open_order",
            dedicated=True,
            json=client._sign_order(
                wire_body(
                    OpenOrderBody,
                    fields,
                    check=_check_order,
                )
            ),
            credential="provider",
            result_processor=response_parser(OpenOrderResponse),
        )
