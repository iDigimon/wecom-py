"""企业微信 mini_app_pay 接口."""

from typing_extensions import Unpack

from .._media import payment_image
from ..core.models import StatusResponse
from ..core.request import validate_request
from ..core.responses import response_parser
from ..models.mini_app_pay import (
    ApplyMchBody,
    ApplyMchResponse,
    CloseOrderBody,
    CreateOrderBody,
    CreateOrderResponse,
    GetApplymentStatusBody,
    GetApplymentStatusResponse,
    GetBillBody,
    GetBillResponse,
    GetOrderBody,
    GetOrderResponse,
    GetRefundDetailBody,
    GetRefundDetailResponse,
    GetSignBody,
    GetSignResponse,
    RefundBody,
    RefundResponse,
    UploadImageResponse,
)
from . import Upload, WorkAPI


class MiniAppPayAPI(WorkAPI):
    """企业微信 mini_app_pay 资源.

    Attributes:
        DOWNLOAD_HOSTS: 当前资源允许的下载域名规则。
        DOWNLOAD_SUBDOMAINS: 当前资源允许的下载域名规则。
    """

    DOWNLOAD_HOSTS = ("api.mch.weixin.qq.com",)
    DOWNLOAD_SUBDOMAINS = ()

    def apply_mch(self, **fields: Unpack[ApplyMchBody]) -> ApplyMchResponse:
        """接口英文名：apply_mch.

        该接口用于提交创建对外收款账户的申请单。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98973

        Args:
            **fields: ApplyMchBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 out_request_no、organization_type、business_license_info、merchant_short_name、id_card_info、contact_info、account_info、sales_scene_info、business_id、user_id。

        Returns:
            ApplyMchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/apply_mch",
            json=self._checked_body(ApplyMchBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ApplyMchResponse),
        )

    def close_order(self, **fields: Unpack[CloseOrderBody]) -> StatusResponse:
        """接口英文名：close_order.

        该接口用于关闭订单。

        https://developer.work.weixin.qq.com/document/path/97324

        Args:
            **fields: CloseOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mch_id、out_trade_no。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/close_order",
            json=self._checked_body(CloseOrderBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def create_order(self, **fields: Unpack[CreateOrderBody]) -> CreateOrderResponse:
        """接口英文名：create_order.

        该接口用于小程序下单。

        https://developer.work.weixin.qq.com/document/path/97322

        Args:
            **fields: CreateOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 app_id、mch_id、out_trade_no、description、amount、payer。

        Returns:
            CreateOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/create_order",
            json=self._checked_body(CreateOrderBody, fields),
            result_processor=response_parser(CreateOrderResponse),
        )

    def get_applyment_status(
        self, **fields: Unpack[GetApplymentStatusBody]
    ) -> GetApplymentStatusResponse:
        """接口英文名：get_applyment_status.

        该接口用于查询申请单状态。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98974

        Args:
            **fields: GetApplymentStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 out_request_no。

        Returns:
            GetApplymentStatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/get_applyment_status",
            json=self._checked_body(GetApplymentStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetApplymentStatusResponse),
        )

    def get_bill(self, **fields: Unpack[GetBillBody]) -> GetBillResponse:
        """接口英文名：get_bill.

        该接口用于交易账单申请。

        https://developer.work.weixin.qq.com/document/path/98115

        Args:
            **fields: GetBillBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 bill_date、mch_id。

        Returns:
            GetBillResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/get_bill",
            json=self._checked_body(GetBillBody, fields),
            result_processor=self._downloads(
                response_parser(GetBillResponse), "download_url"
            ),
        )

    def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于查询订单。

        https://developer.work.weixin.qq.com/document/path/97323

        Args:
            **fields: GetOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mch_id、out_trade_no。

        Returns:
            GetOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/get_order",
            json=self._checked_body(GetOrderBody, fields),
            result_processor=response_parser(GetOrderResponse),
        )

    def get_refund_detail(
        self, **fields: Unpack[GetRefundDetailBody]
    ) -> GetRefundDetailResponse:
        """接口英文名：get_refund_detail.

        该接口用于查询退款。

        https://developer.work.weixin.qq.com/document/path/97352

        Args:
            **fields: GetRefundDetailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mch_id、out_refund_no。

        Returns:
            GetRefundDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/get_refund_detail",
            json=self._checked_body(GetRefundDetailBody, fields),
            result_processor=response_parser(GetRefundDetailResponse),
        )

    def get_sign(self, **fields: Unpack[GetSignBody]) -> GetSignResponse:
        """接口英文名：get_sign.

        该接口用于获取支付签名。

        https://developer.work.weixin.qq.com/document/path/98130

        Args:
            **fields: GetSignBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 app_id、prepay_id、nonce、timestamp。

        Returns:
            GetSignResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/get_sign",
            json=self._checked_body(GetSignBody, fields),
            result_processor=response_parser(GetSignResponse),
        )

    def refund(self, **fields: Unpack[RefundBody]) -> RefundResponse:
        """接口英文名：refund.

        该接口用于申请退款。

        https://developer.work.weixin.qq.com/document/path/97333

        Args:
            **fields: RefundBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mch_id、app_id、out_trade_no、out_refund_no、amount。

        Returns:
            RefundResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/miniapppay/refund",
            json=self._checked_body(RefundBody, fields),
            result_processor=response_parser(RefundResponse),
        )

    @validate_request
    def upload_image(self, *, media: Upload) -> UploadImageResponse:
        """接口英文名：upload_image.

        该接口用于提交图片。

        代开发应用、第三方应用暂不支持此接口。

        支持 JPG、JPEG、PNG 和 BMP 文件。

        https://developer.work.weixin.qq.com/document/path/98972

        Args:
            media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            UploadImageResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._upload(
            "/cgi-bin/miniapppay/upload_image",
            media=payment_image(media),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(UploadImageResponse),
        )
