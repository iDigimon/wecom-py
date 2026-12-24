"""应用许可状态与自动激活策略接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.license.license import (
    GetAppLicenseInfoBody,
    GetAppLicenseInfoResponse,
    GetAutoActiveStatusBody,
    GetAutoActiveStatusResponse,
    SetAutoActiveStatusBody,
    SupportPolicyQueryBody,
    SupportPolicyQueryResponse,
)
from .. import WorkAPI


class LicenseAPI(WorkAPI):
    """管理应用许可状态与自动激活策略."""

    def get_app_license_info(
        self, **fields: Unpack[GetAppLicenseInfoBody]
    ) -> GetAppLicenseInfoResponse:
        """接口英文名：get_app_license_info.

        该接口用于获取应用的接口许可状态。

        https://developer.work.weixin.qq.com/document/path/95844

        Args:
            **fields: GetAppLicenseInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                corp_id: 必填。企业id，协议字段 corpid。
                suite_id: 必填。套件id。
                app_id: 旧的多应用套件中的应用id，新开发者请忽略，协议字段 appid。

        Returns:
            GetAppLicenseInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/get_app_license_info",
            json=self._checked_body(GetAppLicenseInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetAppLicenseInfoResponse),
        )

    def get_auto_active_status(
        self, **fields: Unpack[GetAutoActiveStatusBody]
    ) -> GetAutoActiveStatusResponse:
        """接口英文名：get_auto_active_status.

        该接口用于查询企业的许可自动激活状态。

        https://developer.work.weixin.qq.com/document/path/95874

        Args:
            **fields: GetAutoActiveStatusBody 定义的关键字参数。
                corp_id: 必填。查询的企业corpid。要求服务商为企业购买过接口许可才有查询结果，协议字段 corpid。

        Returns:
            GetAutoActiveStatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/get_auto_active_status",
            json=self._checked_body(GetAutoActiveStatusBody, fields),
            credential="provider",
            result_processor=response_parser(GetAutoActiveStatusResponse),
        )

    def set_auto_active_status(
        self, **fields: Unpack[SetAutoActiveStatusBody]
    ) -> StatusResponse:
        """接口英文名：set_auto_active_status.

        该接口用于设置企业的许可自动激活状态。

        https://developer.work.weixin.qq.com/document/path/95873

        Args:
            **fields: SetAutoActiveStatusBody 定义的关键字参数。
                corp_id: 必填。企业corpid，要求服务商为企业购买过接口许可，购买指支付完成，购买并退款成功包括在内，协议字段 corpid。
                auto_active_status: 必填。许可自动激活状态。0：关闭，1：打开。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/set_auto_active_status",
            json=self._checked_body(SetAutoActiveStatusBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def support_policy_query(
        self, **fields: Unpack[SupportPolicyQueryBody]
    ) -> SupportPolicyQueryResponse:
        """接口英文名：support_policy_query.

        该接口用于民生优惠条件查询。

        https://developer.work.weixin.qq.com/document/path/96515

        Args:
            **fields: SupportPolicyQueryBody 定义的关键字参数。
                corp_id: 必填。企业id，支持加密和非加密的corpid，协议字段 corpid。

        Returns:
            SupportPolicyQueryResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/support_policy_query",
            json=self._checked_body(SupportPolicyQueryBody, fields),
            credential="provider",
            result_processor=response_parser(SupportPolicyQueryResponse),
        )
