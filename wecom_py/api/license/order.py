"""接口许可订单、续期与支付任务接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.license.order import (
    CancelOrderBody,
    CreateNewOrderBody,
    CreateNewOrderJobBody,
    CreateNewOrderJobResponse,
    CreateNewOrderResponse,
    CreateRenewOrderJobBody,
    CreateRenewOrderJobResponse,
    GetOrderBody,
    GetOrderResponse,
    GetUnionOrderBody,
    GetUnionOrderResponse,
    ListOrderAccountBody,
    ListOrderAccountResponse,
    ListOrderBody,
    ListOrderResponse,
    NewOrderJobResultBody,
    NewOrderJobResultResponse,
    PayJobResultBody,
    PayJobResultResponse,
    SubmitNewOrderJobBody,
    SubmitOrderJobBody,
    SubmitOrderJobResponse,
    SubmitPayJobBody,
    SubmitPayJobResponse,
)
from .. import WorkAPI


class OrderAPI(WorkAPI):
    """管理接口许可订单、续期与支付任务."""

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

    def get_new_order_job_result(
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

    def get_pay_job_result(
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
