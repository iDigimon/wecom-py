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

        查询跨度不能超过一个月（按 31 天上限校验）。

        https://developer.work.weixin.qq.com/document/path/93667

        Args:
            **fields: GetBillListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                begin_time: 必填。收款记录开始时间戳，单位为秒。
                end_time: 必填。收款记录结束时间戳，单位为秒。
                payee_user_id: 企业收款成员userid，不填则为全部成员，协议字段 payee_userid。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值1000。

        Returns:
            GetBillListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalpay/get_bill_list",
            json=self._checked_body(
                GetBillListBody,
                fields,
                max_days=31,
            ),
            result_processor=response_parser(GetBillListResponse),
        )

    def get_fund_flow(self, **fields: Unpack[GetFundFlowBody]) -> GetFundFlowResponse:
        """接口英文名：get_fund_flow.

        该接口用于获取资金流水。

        代开发应用、第三方应用暂不支持此接口。

        查询跨度不能超过31天。

        https://developer.work.weixin.qq.com/document/path/98100

        Args:
            **fields: GetFundFlowBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                begin_time: 必填。资金流水记录开始时间。
                end_time: 必填。资金流水记录结束时间。
                mch_id: 商户号ID，若不填写则拉取所有商户号的资金流水。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，默认值100，最大不超过200。

        Returns:
            GetFundFlowResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalpay/get_fund_flow",
            json=self._checked_body(
                GetFundFlowBody,
                fields,
                max_days=31,
            ),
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
            **fields: GetPaymentInfoBody 定义的关键字参数。
                payment_id: 必填。收款项目单号。在中返回。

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
            **fields: GetMerchantBody 定义的关键字参数。
                mch_id: 必填。微信支付商户号,不超过32字节。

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
            **fields: SetMchUseScopeBody 定义的关键字参数。
                mch_id: 必填。微信支付商户号,不超过32字节。
                allow_use_scope: 必填。该商户号使用范围，仅当商户号已绑定时才返回。可传 user、partyid、tagid。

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
