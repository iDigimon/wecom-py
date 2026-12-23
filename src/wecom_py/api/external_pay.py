"""企业微信 external_pay 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.external_pay import (
    GetBillListBody,
    GetBillListResponse,
    GetFundFlowBody,
    GetFundFlowResponse,
    GetMerchantBody,
    GetMerchantResponse,
    GetPaymentInfoBody,
    GetPaymentInfoResponse,
    SetMchUseScopeBody,
)
from . import WorkAPI


class ExternalPayAPI(WorkAPI):
    """企业微信 external_pay 资源."""

    def get_bill_list(self, **fields: Unpack[GetBillListBody]) -> GetBillListResponse:
        """接口英文名：get_bill_list.

        该接口用于获取对外收款记录。

        https://developer.work.weixin.qq.com/document/path/93667

        Args:
            **fields: GetBillListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 begin_time、end_time。

        Returns:
            GetBillListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalpay/get_bill_list",
            json=self._checked_body(GetBillListBody, fields),
            result_processor=response_parser(GetBillListResponse),
        )

    def get_fund_flow(self, **fields: Unpack[GetFundFlowBody]) -> GetFundFlowResponse:
        """接口英文名：get_fund_flow.

        该接口用于获取资金流水。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98100

        Args:
            **fields: GetFundFlowBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 begin_time、end_time。

        Returns:
            GetFundFlowResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalpay/get_fund_flow",
            json=self._checked_body(GetFundFlowBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetFundFlowResponse),
        )

    def get_payment_info(
        self, **fields: Unpack[GetPaymentInfoBody]
    ) -> GetPaymentInfoResponse:
        """接口英文名：get_payment_info.

        该接口用于获取收款项目的商户单号。

        https://developer.work.weixin.qq.com/document/path/95944

        Args:
            **fields: GetPaymentInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 payment_id。

        Returns:
            GetPaymentInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalpay/get_payment_info",
            json=self._checked_body(GetPaymentInfoBody, fields),
            result_processor=response_parser(GetPaymentInfoResponse),
        )

    def get_merchant(self, **fields: Unpack[GetMerchantBody]) -> GetMerchantResponse:
        """接口英文名：getmerchant.

        该接口用于查询商户号详情。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93666

        Args:
            **fields: GetMerchantBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mch_id。

        Returns:
            GetMerchantResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalpay/getmerchant",
            json=self._checked_body(GetMerchantBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetMerchantResponse),
        )

    def set_mch_use_scope(self, **fields: Unpack[SetMchUseScopeBody]) -> StatusResponse:
        """接口英文名：set_mch_use_scope.

        该接口用于设置商户号使用范围。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93666

        Args:
            **fields: SetMchUseScopeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mch_id、allow_use_scope。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalpay/set_mch_use_scope",
            json=self._checked_body(SetMchUseScopeBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
