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
            **fields: ActiveAccountBody 定义的关键字参数。
                active_code: 必填。账号激活码。
                corp_id: 必填。激活码所属企业corpid，协议字段 corpid。
                user_id: 必填。成员标识，协议字段 userid。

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
            **fields: ActiveAccountByTypeBody 定义的关键字参数。
                type: 必填。账号类型。1：基础账号 2：互通账号。
                corp_id: 必填。激活码所属企业corpid，协议字段 corpid。
                user_id: 必填。成员标识，协议字段 userid。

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
            **fields: BatchActiveAccountBody 定义的关键字参数。
                corp_id: 必填。激活码所属企业corpid，协议字段 corpid。
                active_list: 必填。需要激活的账号列表。每项须含 active_code、userid。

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
            **fields: BatchGetActiveInfoByCodeBody 定义的关键字参数。
                corp_id: 必填。要查询的企业的corpid，协议字段 corpid。
                active_code_list: 必填。激活码列表，最多不超过1000个。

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
            **fields: BatchShareActiveCodeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                from_corp_id: 必填。上游/上级企业corpid，协议字段 from_corpid。
                to_corp_id: 必填。下游/下级企业corpid，协议字段 to_corpid。
                share_list: 必填。分配的接口许可列表。
                    每次分配激活码不可超过1000个，且每次分配给下游/下级企业的激活码数不可超过上下游/企业互联通讯录中该下游企业人数的2倍。
                    每项须含 active_code。
                corp_link_type: 分配场景，0 表示上下游，1 表示企业互联，默认 0。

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
            **fields: BatchTransferLicenseBody 定义的关键字参数。
                corp_id: 必填。待绑定激活的成员所属企业corpid，协议字段 corpid。
                transfer_list: 必填。继承信息列表。每项须含 handover_userid、takeover_userid。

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
            **fields: CancelOrderBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                order_id: 必填。订单id。
                corp_id: 企业id。如果是多企业新购订单时不填，否则必填，协议字段 corpid。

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

        每家企业的基础账号与互通账号数量不能同时为零。每类最多 100 万个，新购时长为 31 至 1860 天。

        https://developer.work.weixin.qq.com/document/path/95644

        Args:
            **fields: CreateNewOrderBody 定义的关键字参数。
                corp_id: 必填。企业id，协议字段 corpid。
                buyer_user_id: 必填。下单人。服务商企业内成员的明文userid。
                    该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员。
                    最终也支持由其他人支付，协议字段 buyer_userid。
                account_count: 必填。账号个数详情，基础账号跟互通账号不能同时为0。
                    可传 base_count、external_contact_count。
                account_duration: 必填。账号购买时长。
                    总购买时长为(months*31+days)天，最少购买1个月(31天)，最多购买60个月(1860天)。
                    若企业为服务商测试企业，只支持购买1个月，不支持指定天购买。可传 months、days。

        Returns:
            CreateNewOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/create_new_order",
            json=self._checked_body(
                CreateNewOrderBody,
                fields,
            ),
            credential="provider",
            result_processor=response_parser(CreateNewOrderResponse),
        )

    def create_new_order_job(
        self, **fields: Unpack[CreateNewOrderJobBody]
    ) -> CreateNewOrderJobResponse:
        """接口英文名：create_new_order_job.

        该接口用于创建多企业新购任务。

        每家企业的基础账号与互通账号数量不能同时为零。每类最多 100 万个，新购时长为 31 至 1860 天。

        https://developer.work.weixin.qq.com/document/path/98892

        Args:
            **fields: CreateNewOrderJobBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                buy_list: 必填。企业新购信息列表。每次最多传10个，每个jobid最多关联100000个BuyInfo。
                    每项须含 corpid、account_count、account_duration。
                job_id: 多企业新购任务id：不传：默认创建一个新任务。
                    有传：必须为第一次调用后返回的jobid，可以通过该接口将该任务关联多个新企业的购买账号信息，协议字段 jobid。

        Returns:
            CreateNewOrderJobResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/create_new_order_job",
            json=self._checked_body(
                CreateNewOrderJobBody,
                fields,
            ),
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
            **fields: CreateRenewOrderJobBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                corp_id: 必填。企业id，协议字段 corpid。
                account_list: 必填。续期的账号列表，每次最多1000个。
                    同一个jobid最多关联1000000个基础账号跟1000000个互通账号。每项须含 userid、type。
                job_id: 任务id，若不传则默认创建一个新任务。
                    若指定第一次调用后拿到jobid，可以通过该接口将jobid关联多个userid，协议字段 jobid。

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
            **fields: GetActiveInfoByCodeBody 定义的关键字参数。
                corp_id: 必填。要查询的企业的corpid，协议字段 corpid。
                active_code: 必填。激活码。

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
            **fields: GetActiveInfoByUserBody 定义的关键字参数。
                corp_id: 必填。企业corpid，协议字段 corpid。
                user_id: 必填。成员标识，协议字段 userid。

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

    def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于获取订单详情。

        https://developer.work.weixin.qq.com/document/path/95648

        Args:
            **fields: GetOrderBody 定义的关键字参数。
                order_id: 必填。订单id。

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
            **fields: GetUnionOrderBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                order_id: 必填。订单id。
                limit: 返回的最大记录数，整型，最大值1000，默认值500。
                cursor: 用于分页查询的游标，字符串类型，填写上一次调用返回的 next_cursor，首次调用可不填。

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
            **fields: ListActivedAccountBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                corp_id: 必填。企业corpid。若为上下游场景，为上游企业corpid，协议字段 corpid。
                limit: 返回的最大记录数，整型，最大值1000，默认值500。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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

        查询跨度不能超过31天。start_time 和 end_time 须同时提供或同时省略。

        https://developer.work.weixin.qq.com/document/path/95647

        Args:
            **fields: ListOrderBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                corp_id: 企业id。若指定corpid且corpid为服务商测试企业，则返回的订单列表为测试订单列表。
                    否则只返回正式订单列表，协议字段 corpid。
                start_time: 开始时间,下单时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
                end_time: 结束时间,下单时间。起始时间跟结束时间不能超过31天。可不填。
                    但是不能单独指定该字段，start_time跟end_time必须同时指定。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值1000，默认值500。

        Returns:
            ListOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/list_order",
            json=wire_body(
                ListOrderBody,
                fields,
                max_days=31,
                together=("start_time", "end_time"),
            ),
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
            **fields: ListOrderAccountBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                order_id: 必填。订单号。
                limit: 返回的最大记录数，整型，最大值1000，默认值500。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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
            **fields: NewOrderJobResultBody 定义的关键字参数。
                job_id: 必填。多企业新购任务id：不传：默认创建一个新任务。
                    有传：必须为第一次调用后返回的jobid，可以通过该接口将该任务关联多个新企业的购买账号信息，协议字段 jobid。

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
            **fields: PayJobResultBody 定义的关键字参数。
                job_id: 必填。支付任务的jobid，协议字段 jobid。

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

    def submit_new_order_job(
        self, **fields: Unpack[SubmitNewOrderJobBody]
    ) -> StatusResponse:
        """接口英文名：submit_new_order_job.

        该接口用于提交多企业新购订单。

        https://developer.work.weixin.qq.com/document/path/98892

        Args:
            **fields: SubmitNewOrderJobBody 定义的关键字参数。
                job_id: 必填。多企业新购任务id：不传：默认创建一个新任务。
                    有传：必须为第一次调用后返回的jobid，可以通过该接口将该任务关联多个新企业的购买账号信息，协议字段 jobid。
                buyer_user_id: 必填。下单人，服务商企业内成员的明文userid。
                    该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员，
                    协议字段 buyer_userid。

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
            **fields: SubmitOrderJobBody 定义的关键字参数。
                job_id: 必填。任务id，若不传则默认创建一个新任务。
                    若指定第一次调用后拿到jobid，可以通过该接口将jobid关联多个userid，协议字段 jobid。
                buyer_user_id: 必填。下单人，服务商企业内成员的明文userid。
                    该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员，
                    协议字段 buyer_userid。
                account_duration: 必填。账号购买时长。可传 months、days。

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
            **fields: SubmitPayJobBody 定义的关键字参数。
                payer_user_id: 必填。支付人，服务商企业内成员的明文userid，用于充值账户的流水记录。
                    该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员，
                    协议字段 payer_userid。
                order_id: 必填。要使用充值账户余额支付的接口许可订单id。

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
