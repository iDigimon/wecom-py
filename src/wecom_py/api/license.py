"""企业微信 license 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.license import (
    ActiveAccountBody,
    ActiveAccountByTypeBody,
    BatchActiveAccountBody,
    BatchActiveAccountResponse,
    BatchGetActiveInfoByCodeBody,
    BatchGetActiveInfoByCodeResponse,
    BatchShareActiveCodeBody,
    BatchShareActiveCodeResponse,
    BatchTransferLicenseBody,
    BatchTransferLicenseResponse,
    CancelOrderBody,
    CreateNewOrderBody,
    CreateNewOrderJobBody,
    CreateNewOrderJobResponse,
    CreateNewOrderResponse,
    CreateRenewOrderJobBody,
    CreateRenewOrderJobResponse,
    GetActiveInfoByCodeBody,
    GetActiveInfoByCodeResponse,
    GetActiveInfoByUserBody,
    GetActiveInfoByUserResponse,
    GetAppLicenseInfoBody,
    GetAppLicenseInfoResponse,
    GetAutoActiveStatusBody,
    GetAutoActiveStatusResponse,
    GetOrderBody,
    GetOrderResponse,
    GetUnionOrderBody,
    GetUnionOrderResponse,
    ListActivedAccountBody,
    ListActivedAccountResponse,
    ListOrderAccountBody,
    ListOrderAccountResponse,
    ListOrderBody,
    ListOrderResponse,
    NewOrderJobResultBody,
    NewOrderJobResultResponse,
    PayJobResultBody,
    PayJobResultResponse,
    SetAutoActiveStatusBody,
    SubmitNewOrderJobBody,
    SubmitOrderJobBody,
    SubmitOrderJobResponse,
    SubmitPayJobBody,
    SubmitPayJobResponse,
    SupportPolicyQueryBody,
    SupportPolicyQueryResponse,
)
from . import WorkAPI


class LicenseAPI(WorkAPI):
    """企业微信 license 资源."""

    def active_account(self, **fields: Unpack[ActiveAccountBody]) -> StatusResponse:
        """接口英文名：active_account.

        该接口用于激活账号。

        https://developer.work.weixin.qq.com/document/path/95553

        Args:
            **fields: ActiveAccountBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 active_code、corp_id、user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/active_account",
            json=self._checked_body(ActiveAccountBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def active_account_by_type(
        self, **fields: Unpack[ActiveAccountByTypeBody]
    ) -> StatusResponse:
        """接口英文名：active_account_by_type.

        该接口用于指定账号类型激活。

        https://developer.work.weixin.qq.com/document/path/95553

        Args:
            **fields: ActiveAccountByTypeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 type、corp_id、user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/active_account_by_type",
            json=self._checked_body(ActiveAccountByTypeBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def batch_active_account(
        self, **fields: Unpack[BatchActiveAccountBody]
    ) -> BatchActiveAccountResponse:
        """接口英文名：batch_active_account.

        该接口用于批量激活账号。

        https://developer.work.weixin.qq.com/document/path/95553

        Args:
            **fields: BatchActiveAccountBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、active_list。

        Returns:
            BatchActiveAccountResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/batch_active_account",
            json=self._checked_body(BatchActiveAccountBody, fields),
            credential="provider",
            result_processor=response_parser(BatchActiveAccountResponse),
        )

    def batch_get_active_info_by_code(
        self, **fields: Unpack[BatchGetActiveInfoByCodeBody]
    ) -> BatchGetActiveInfoByCodeResponse:
        """接口英文名：batch_get_active_info_by_code.

        该接口用于批量获取激活码详情。

        https://developer.work.weixin.qq.com/document/path/95552

        Args:
            **fields: BatchGetActiveInfoByCodeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、active_code_list。

        Returns:
            BatchGetActiveInfoByCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/batch_get_active_info_by_code",
            json=self._checked_body(BatchGetActiveInfoByCodeBody, fields),
            credential="provider",
            result_processor=response_parser(BatchGetActiveInfoByCodeResponse),
        )

    def batch_share_active_code(
        self, **fields: Unpack[BatchShareActiveCodeBody]
    ) -> BatchShareActiveCodeResponse:
        """接口英文名：batch_share_active_code.

        该接口用于分配激活码给下游/下级企业。

        https://developer.work.weixin.qq.com/document/path/96059

        Args:
            **fields: BatchShareActiveCodeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 from_corp_id、to_corp_id、share_list。

        Returns:
            BatchShareActiveCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/batch_share_active_code",
            json=self._checked_body(BatchShareActiveCodeBody, fields),
            credential="provider",
            result_processor=response_parser(BatchShareActiveCodeResponse),
        )

    def batch_transfer_license(
        self, **fields: Unpack[BatchTransferLicenseBody]
    ) -> BatchTransferLicenseResponse:
        """接口英文名：batch_transfer_license.

        该接口用于账号继承。

        https://developer.work.weixin.qq.com/document/path/95673

        Args:
            **fields: BatchTransferLicenseBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、transfer_list。

        Returns:
            BatchTransferLicenseResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/batch_transfer_license",
            json=self._checked_body(BatchTransferLicenseBody, fields),
            credential="provider",
            result_processor=response_parser(BatchTransferLicenseResponse),
        )

    def cancel_order(self, **fields: Unpack[CancelOrderBody]) -> StatusResponse:
        """接口英文名：cancel_order.

        该接口用于取消订单。

        https://developer.work.weixin.qq.com/document/path/96106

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
            "/cgi-bin/license/cancel_order",
            json=self._checked_body(CancelOrderBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def create_new_order(
        self, **fields: Unpack[CreateNewOrderBody]
    ) -> CreateNewOrderResponse:
        """接口英文名：create_new_order.

        该接口用于下单购买账号。

        https://developer.work.weixin.qq.com/document/path/95644

        Args:
            **fields: CreateNewOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、buyer_user_id、account_count、account_duration。

        Returns:
            CreateNewOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/create_new_order",
            json=self._checked_body(CreateNewOrderBody, fields),
            credential="provider",
            result_processor=response_parser(CreateNewOrderResponse),
        )

    def create_new_order_job(
        self, **fields: Unpack[CreateNewOrderJobBody]
    ) -> CreateNewOrderJobResponse:
        """接口英文名：create_new_order_job.

        该接口用于创建多企业新购任务。

        https://developer.work.weixin.qq.com/document/path/98892

        Args:
            **fields: CreateNewOrderJobBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 buy_list。

        Returns:
            CreateNewOrderJobResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/create_new_order_job",
            json=self._checked_body(CreateNewOrderJobBody, fields),
            credential="provider",
            result_processor=response_parser(CreateNewOrderJobResponse),
        )

    def create_renew_order_job(
        self, **fields: Unpack[CreateRenewOrderJobBody]
    ) -> CreateRenewOrderJobResponse:
        """接口英文名：create_renew_order_job.

        该接口用于创建续期任务。

        https://developer.work.weixin.qq.com/document/path/95646

        Args:
            **fields: CreateRenewOrderJobBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、account_list。

        Returns:
            CreateRenewOrderJobResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/create_renew_order_job",
            json=self._checked_body(CreateRenewOrderJobBody, fields),
            credential="provider",
            result_processor=response_parser(CreateRenewOrderJobResponse),
        )

    def get_active_info_by_code(
        self, **fields: Unpack[GetActiveInfoByCodeBody]
    ) -> GetActiveInfoByCodeResponse:
        """接口英文名：get_active_info_by_code.

        该接口用于获取激活码详情。

        https://developer.work.weixin.qq.com/document/path/95552

        Args:
            **fields: GetActiveInfoByCodeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、active_code。

        Returns:
            GetActiveInfoByCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/get_active_info_by_code",
            json=self._checked_body(GetActiveInfoByCodeBody, fields),
            credential="provider",
            result_processor=response_parser(GetActiveInfoByCodeResponse),
        )

    def get_active_info_by_user(
        self, **fields: Unpack[GetActiveInfoByUserBody]
    ) -> GetActiveInfoByUserResponse:
        """接口英文名：get_active_info_by_user.

        该接口用于获取成员的激活详情。

        https://developer.work.weixin.qq.com/document/path/95555

        Args:
            **fields: GetActiveInfoByUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、user_id。

        Returns:
            GetActiveInfoByUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/get_active_info_by_user",
            json=self._checked_body(GetActiveInfoByUserBody, fields),
            credential="provider",
            result_processor=response_parser(GetActiveInfoByUserResponse),
        )

    def get_app_license_info(
        self, **fields: Unpack[GetAppLicenseInfoBody]
    ) -> GetAppLicenseInfoResponse:
        """接口英文名：get_app_license_info.

        该接口用于获取应用的接口许可状态。

        https://developer.work.weixin.qq.com/document/path/95844

        Args:
            **fields: GetAppLicenseInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、suite_id。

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
            **fields: GetAutoActiveStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id。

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

    def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于获取订单详情。

        https://developer.work.weixin.qq.com/document/path/95648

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
            "/cgi-bin/license/get_order",
            json=self._checked_body(GetOrderBody, fields),
            credential="provider",
            result_processor=response_parser(GetOrderResponse),
        )

    def get_union_order(
        self, **fields: Unpack[GetUnionOrderBody]
    ) -> GetUnionOrderResponse:
        """接口英文名：get_union_order.

        该接口用于获取多企业订单详情。

        https://developer.work.weixin.qq.com/document/path/98893

        Args:
            **fields: GetUnionOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 order_id。

        Returns:
            GetUnionOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/get_union_order",
            json=self._checked_body(GetUnionOrderBody, fields),
            credential="provider",
            result_processor=response_parser(GetUnionOrderResponse),
        )

    def list_actived_account(
        self, **fields: Unpack[ListActivedAccountBody]
    ) -> ListActivedAccountResponse:
        """接口英文名：list_actived_account.

        该接口用于获取企业的账号列表。

        https://developer.work.weixin.qq.com/document/path/95544

        Args:
            **fields: ListActivedAccountBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id。

        Returns:
            ListActivedAccountResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/list_actived_account",
            json=self._checked_body(ListActivedAccountBody, fields),
            credential="provider",
            result_processor=response_parser(ListActivedAccountResponse),
        )

    def list_order(self, **fields: Unpack[ListOrderBody]) -> ListOrderResponse:
        """接口英文名：list_order.

        该接口用于获取订单列表。

        https://developer.work.weixin.qq.com/document/path/95647

        Args:
            **fields: ListOrderBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/list_order",
            json=wire_body(ListOrderBody, fields),
            credential="provider",
            result_processor=response_parser(ListOrderResponse),
        )

    def list_order_account(
        self, **fields: Unpack[ListOrderAccountBody]
    ) -> ListOrderAccountResponse:
        """接口英文名：list_order_account.

        该接口用于获取订单中的账号列表。

        https://developer.work.weixin.qq.com/document/path/95649

        Args:
            **fields: ListOrderAccountBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 order_id。

        Returns:
            ListOrderAccountResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/list_order_account",
            json=self._checked_body(ListOrderAccountBody, fields),
            credential="provider",
            result_processor=response_parser(ListOrderAccountResponse),
        )

    def new_order_job_result(
        self, **fields: Unpack[NewOrderJobResultBody]
    ) -> NewOrderJobResultResponse:
        """接口英文名：new_order_job_result.

        该接口用于获取多企业新购订单提交结果。

        https://developer.work.weixin.qq.com/document/path/98892

        Args:
            **fields: NewOrderJobResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id。

        Returns:
            NewOrderJobResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/new_order_job_result",
            json=self._checked_body(NewOrderJobResultBody, fields),
            credential="provider",
            result_processor=response_parser(NewOrderJobResultResponse),
        )

    def pay_job_result(
        self, **fields: Unpack[PayJobResultBody]
    ) -> PayJobResultResponse:
        """接口英文名：pay_job_result.

        该接口用于获取订单支付结果。

        https://developer.work.weixin.qq.com/document/path/99415

        Args:
            **fields: PayJobResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id。

        Returns:
            PayJobResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/pay_job_result",
            json=self._checked_body(PayJobResultBody, fields),
            credential="provider",
            result_processor=response_parser(PayJobResultResponse),
        )

    def set_auto_active_status(
        self, **fields: Unpack[SetAutoActiveStatusBody]
    ) -> StatusResponse:
        """接口英文名：set_auto_active_status.

        该接口用于设置企业的许可自动激活状态。

        https://developer.work.weixin.qq.com/document/path/95873

        Args:
            **fields: SetAutoActiveStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、auto_active_status。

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

    def submit_new_order_job(
        self, **fields: Unpack[SubmitNewOrderJobBody]
    ) -> StatusResponse:
        """接口英文名：submit_new_order_job.

        该接口用于提交多企业新购订单。

        https://developer.work.weixin.qq.com/document/path/98892

        Args:
            **fields: SubmitNewOrderJobBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id、buyer_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/submit_new_order_job",
            json=self._checked_body(SubmitNewOrderJobBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def submit_order_job(
        self, **fields: Unpack[SubmitOrderJobBody]
    ) -> SubmitOrderJobResponse:
        """接口英文名：submit_order_job.

        该接口用于提交续期订单。

        https://developer.work.weixin.qq.com/document/path/95646

        Args:
            **fields: SubmitOrderJobBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id、buyer_user_id、account_duration。

        Returns:
            SubmitOrderJobResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/submit_order_job",
            json=self._checked_body(SubmitOrderJobBody, fields),
            credential="provider",
            result_processor=response_parser(SubmitOrderJobResponse),
        )

    def submit_pay_job(
        self, **fields: Unpack[SubmitPayJobBody]
    ) -> SubmitPayJobResponse:
        """接口英文名：submit_pay_job.

        该接口用于提交余额支付订单任务。

        https://developer.work.weixin.qq.com/document/path/99415

        Args:
            **fields: SubmitPayJobBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 payer_user_id、order_id。

        Returns:
            SubmitPayJobResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/submit_pay_job",
            json=self._checked_body(SubmitPayJobBody, fields),
            credential="provider",
            result_processor=response_parser(SubmitPayJobResponse),
        )

    def support_policy_query(
        self, **fields: Unpack[SupportPolicyQueryBody]
    ) -> SupportPolicyQueryResponse:
        """接口英文名：support_policy_query.

        该接口用于民生优惠条件查询。

        https://developer.work.weixin.qq.com/document/path/96515

        Args:
            **fields: SupportPolicyQueryBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id。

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
