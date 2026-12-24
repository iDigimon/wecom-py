"""企业微信 license 数据模型."""

from typing import Annotated, Literal

from pydantic import AfterValidator, Field
from typing_extensions import Required, TypedDict

from ..core.models import BinaryFlag, IntOption, JSONValue, RequestFields
from ..core.models import StatusResponse as StatusResponse


class AccountActivation(RequestFields, total=False):
    """成员账号激活信息.

    Attributes:
        active_code: 必填。账号激活码。
        userid: 必填。待激活成员的 UserID。
    """

    active_code: Required[str]
    userid: Required[str]


class SharedCode(RequestFields, total=False):
    """共享激活码.

    Attributes:
        active_code: 必填。要共享的账号激活码。
    """

    active_code: Required[str]


class LicenseTransfer(RequestFields, total=False):
    """账号许可转移关系.

    Attributes:
        handover_userid: 必填。原持有成员的 UserID。
        takeover_userid: 必填。接收成员的 UserID。
    """

    handover_userid: Required[str]
    takeover_userid: Required[str]


class AccountCount(RequestFields, total=False):
    """接口许可购买数量.

    Attributes:
        base_count: 基础账号数。
        external_contact_count: 互通账号数。
    """

    base_count: Annotated[int, Field(ge=0, le=1000000)]
    external_contact_count: Annotated[int, Field(ge=0, le=1000000)]


class AccountDuration(RequestFields, total=False):
    """接口许可有效期.

    Attributes:
        months: 购买月数。
        days: 购买天数。
    """

    months: int
    days: int


def _check_account_counts(counts: AccountCount) -> AccountCount:
    """检查每家企业是否至少购买一个账号.

    Args:
        counts: 新购基础账号和互通账号的数量。

    Returns:
        通过校验的账号数量。

    Raises:
        ValueError: 两类账号的数量均为零或未指定。
    """
    if not counts.get("base_count") and not counts.get("external_contact_count"):
        raise ValueError("At least one account is required per enterprise")
    return counts


def _check_purchase_duration(duration: AccountDuration) -> AccountDuration:
    """按每月 31 天检查新购许可时长.

    Args:
        duration: 以月和天指定的购买时长。

    Returns:
        通过校验的原始时长。

    Raises:
        ValueError: 购买时长超出 31 至 1860 天。
    """
    months = duration.get("months", 0)
    days = duration.get("days", 0)
    if min(months, days) < 0 or not 31 <= months * 31 + days <= 1860:
        raise ValueError("License duration must be between 31 and 1860 days")
    return duration


class LicensePurchase(RequestFields, total=False):
    """按企业批量下单的购买项.

    Attributes:
        corpid: 购买许可的企业标识。
        account_count: 账号数。
        account_duration: 购买时长。
        auto_active_status: 自动激活设置。
    """

    corpid: Required[str]
    account_count: Required[
        Annotated[AccountCount, AfterValidator(_check_account_counts)]
    ]
    account_duration: Required[
        Annotated[AccountDuration, AfterValidator(_check_purchase_duration)]
    ]
    auto_active_status: int


class Renewal(RequestFields, total=False):
    """成员账号续期项.

    Attributes:
        userid: 必填。续费成员的 UserID。
        type: 必填。账号类型，1 基础账号，2 互通账号。
    """

    userid: Required[str]
    type: Required[IntOption[Literal[1, 2]]]


class ActiveAccountBody(TypedDict, total=False):
    """激活账号的 JSON 业务字段.

    Attributes:
        active_code: 账号激活码，必填。
        corp_id: 激活码所属企业corpid，协议字段 corpid，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    active_code: Required[str]
    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class ActiveAccountByTypeBody(TypedDict, total=False):
    """指定账号类型激活的 JSON 业务字段.

    Attributes:
        type: 账号类型。1：基础账号 2：互通账号，必填。
        corp_id: 激活码所属企业corpid，协议字段 corpid，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    type: Required[IntOption[Literal[1, 2]]]
    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class BatchActiveAccountBody(TypedDict, total=False):
    """批量激活账号的 JSON 业务字段.

    Attributes:
        corp_id: 激活码所属企业corpid，协议字段 corpid，必填。
        active_list: 需要激活的账号列表，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    active_list: Required[list[AccountActivation]]


class BatchActiveAccountResponse(StatusResponse):
    """批量激活账号的返回字段.

    Attributes:
        active_result: 激活结果列表。
    """

    active_result: JSONValue = Field(None, description="激活结果列表")


class BatchGetActiveInfoByCodeBody(TypedDict, total=False):
    """批量获取激活码详情的 JSON 业务字段.

    Attributes:
        corp_id: 要查询的企业的corpid，协议字段 corpid，必填。
        active_code_list: 激活码列表，最多不超过1000个，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    active_code_list: Required[Annotated[list[str], Field(max_length=1000)]]


class BatchGetActiveInfoByCodeResponse(StatusResponse):
    """批量获取激活码详情的返回字段.

    Attributes:
        active_info_list: 账号码信息列表。
        invalid_active_code_list: 无效的激活码列表。
    """

    active_info_list: JSONValue = Field(None, description="账号码信息列表")
    invalid_active_code_list: JSONValue = Field(None, description="无效的激活码列表")


class BatchShareActiveCodeBody(TypedDict, total=False):
    """分配激活码给下游/下级企业的 JSON 业务字段.

    Attributes:
        from_corp_id: 上游/上级企业corpid，协议字段 from_corpid，必填。
        to_corp_id: 下游/下级企业corpid，协议字段 to_corpid，必填。
        share_list: 分配的接口许可列表。每次分配激活码不可超过1000个，且每次分配给下游/下级企业的激活码数不可超过上下游/企业互联通讯录中该下游企业人数的2倍，必填。
        corp_link_type: 分配场景，0 表示上下游，1 表示企业互联，默认 0。
    """

    from_corp_id: Required[Annotated[str, Field(alias="from_corpid")]]
    to_corp_id: Required[Annotated[str, Field(alias="to_corpid")]]
    share_list: Required[list[SharedCode]]
    corp_link_type: BinaryFlag


class BatchShareActiveCodeResponse(StatusResponse):
    """分配激活码给下游/下级企业的返回字段.

    Attributes:
        share_result: 分配结果，仅分配失败的会返回。
    """

    share_result: JSONValue = Field(None, description="分配结果，仅分配失败的会返回")


class BatchTransferLicenseBody(TypedDict, total=False):
    """账号继承的 JSON 业务字段.

    Attributes:
        corp_id: 待绑定激活的成员所属企业corpid，协议字段 corpid，必填。
        transfer_list: 继承信息列表，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    transfer_list: Required[list[LicenseTransfer]]


class BatchTransferLicenseResponse(StatusResponse):
    """账号继承的返回字段.

    Attributes:
        transfer_result: 各项许可转移结果。
    """

    transfer_result: JSONValue = Field(None, description="transfer_result")


class CancelOrderBody(TypedDict, total=False):
    """取消订单的 JSON 业务字段.

    Attributes:
        order_id: 订单id，必填。
        corp_id: 企业id。如果是多企业新购订单时不填，否则必填，协议字段 corpid。
    """

    order_id: Required[str]
    corp_id: Annotated[str, Field(alias="corpid")]


class CreateNewOrderBody(TypedDict, total=False):
    """下单购买账号的 JSON 业务字段.

    Attributes:
        corp_id: 企业id，协议字段 corpid，必填。
        buyer_user_id: 下单人。服务商企业内成员的明文userid。该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员。最终也支持由其他人支付，协议字段 buyer_userid，必填。
        account_count: 账号个数详情，基础账号跟互通账号不能同时为0，必填。
        account_duration: 账号购买时长。总购买时长为(months*31+days)天，最少购买1个月(31天)，最多购买60个月(1860天)。若企业为服务商测试企业，只支持购买1个月，不支持指定天购买，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    buyer_user_id: Required[Annotated[str, Field(alias="buyer_userid")]]
    account_count: Required[
        Annotated[AccountCount, AfterValidator(_check_account_counts)]
    ]
    account_duration: Required[
        Annotated[AccountDuration, AfterValidator(_check_purchase_duration)]
    ]


class CreateNewOrderJobBody(TypedDict, total=False):
    """创建多企业新购任务的 JSON 业务字段.

    Attributes:
        buy_list: 企业新购信息列表。每次最多传10个，每个jobid最多关联100000个BuyInfo，必填。
        job_id: 多企业新购任务id：不传：默认创建一个新任务。有传：必须为第一次调用后返回的jobid，可以通过该接口将该任务关联多个新企业的购买账号信息，协议字段 jobid。
    """

    buy_list: Required[
        Annotated[list[LicensePurchase], Field(min_length=1, max_length=10)]
    ]
    job_id: Annotated[str, Field(alias="jobid")]


class CreateNewOrderJobResponse(StatusResponse):
    """创建多企业新购任务的返回字段.

    Attributes:
        job_id: 多企业新购任务id，当请求包中未指定jobid时，会生成一个新的jobid返回，协议字段 jobid。
        invalid_list: 不合法的新购信息列表，详见**InvalidInfo。
    """

    job_id: JSONValue = Field(
        None,
        alias="jobid",
        description="多企业新购任务id，当请求包中未指定jobid时，会生成一个新的jobid返回",
    )
    invalid_list: JSONValue = Field(
        None, description="不合法的新购信息列表，详见**InvalidInfo"
    )


class CreateNewOrderResponse(StatusResponse):
    """下单购买账号的返回字段.

    Attributes:
        order_id: 订单号。
    """

    order_id: JSONValue = Field(None, description="订单号")


class CreateRenewOrderJobBody(TypedDict, total=False):
    """创建续期任务的 JSON 业务字段.

    Attributes:
        corp_id: 企业id，协议字段 corpid，必填。
        account_list: 续期的账号列表，每次最多1000个。同一个jobid最多关联1000000个基础账号跟1000000个互通账号，必填。
        job_id: 任务id，若不传则默认创建一个新任务。若指定第一次调用后拿到jobid，可以通过该接口将jobid关联多个userid，协议字段 jobid。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    account_list: Required[list[Renewal]]
    job_id: Annotated[str, Field(alias="jobid")]


class CreateRenewOrderJobResponse(StatusResponse):
    """创建续期任务的返回字段.

    Attributes:
        job_id: 任务id，请求包中未指定jobid时，会生成一个新的jobid返回，协议字段 jobid。
        invalid_account_list: 不合法的续期账号列表。
    """

    job_id: JSONValue = Field(
        None,
        alias="jobid",
        description="任务id，请求包中未指定jobid时，会生成一个新的jobid返回",
    )
    invalid_account_list: JSONValue = Field(None, description="不合法的续期账号列表")


class GetActiveInfoByCodeBody(TypedDict, total=False):
    """获取激活码详情的 JSON 业务字段.

    Attributes:
        corp_id: 要查询的企业的corpid，协议字段 corpid，必填。
        active_code: 激活码，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    active_code: Required[str]


class GetActiveInfoByCodeResponse(StatusResponse):
    """获取激活码详情的返回字段.

    Attributes:
        active_info: 账号码信息。
    """

    active_info: JSONValue = Field(None, description="账号码信息")


class GetActiveInfoByUserBody(TypedDict, total=False):
    """获取成员的激活详情的 JSON 业务字段.

    Attributes:
        corp_id: 企业corpid，协议字段 corpid，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetActiveInfoByUserResponse(StatusResponse):
    """获取成员的激活详情的返回字段.

    Attributes:
        active_status: 账号激活状态。
        active_info_list: 账号列表，同一个userid同类账号最多只能有一个。
    """

    active_status: JSONValue = Field(None, description="账号激活状态")
    active_info_list: JSONValue = Field(
        None, description="账号列表，同一个userid同类账号最多只能有一个"
    )


class GetAppLicenseInfoBody(TypedDict, total=False):
    """获取应用的接口许可状态的 JSON 业务字段.

    Attributes:
        corp_id: 企业id，协议字段 corpid，必填。
        suite_id: 套件id，必填。
        app_id: 旧的多应用套件中的应用id，新开发者请忽略，协议字段 appid。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    suite_id: Required[str]
    app_id: Annotated[int, Field(alias="appid")]


class GetAppLicenseInfoResponse(StatusResponse):
    """获取应用的接口许可状态的返回字段.

    Attributes:
        license_status: license检查开启状态。
        trail_info: 应用license试用期信息。
        license_check_time: 接口开启拦截校验时间。
    """

    license_status: JSONValue = Field(None, description="license检查开启状态")
    trail_info: JSONValue = Field(None, description="应用license试用期信息")
    license_check_time: JSONValue = Field(None, description="接口开启拦截校验时间")


class GetAutoActiveStatusBody(TypedDict, total=False):
    """查询企业的许可自动激活状态的 JSON 业务字段.

    Attributes:
        corp_id: 查询的企业corpid。要求服务商为企业购买过接口许可才有查询结果，协议字段 corpid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]


class GetAutoActiveStatusResponse(StatusResponse):
    """查询企业的许可自动激活状态的返回字段.

    Attributes:
        auto_active_status: 许可自动激活状态。
    """

    auto_active_status: JSONValue = Field(None, description="许可自动激活状态")


class GetOrderBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段.

    Attributes:
        order_id: 订单id，必填。
    """

    order_id: Required[str]


class GetOrderResponse(StatusResponse):
    """获取订单详情的返回字段.

    Attributes:
        order: 订单详情。
    """

    order: JSONValue = Field(None, description="订单详情")


class GetUnionOrderBody(TypedDict, total=False):
    """获取多企业订单详情的 JSON 业务字段.

    Attributes:
        order_id: 订单id，必填。
        limit: 返回的最大记录数，整型，最大值1000，默认值500。
        cursor: 用于分页查询的游标，字符串类型，填写上一次调用返回的 next_cursor，首次调用可不填。
    """

    order_id: Required[str]
    limit: Annotated[int, Field(le=1000)]
    cursor: str


class GetUnionOrderResponse(StatusResponse):
    """获取多企业订单详情的返回字段.

    Attributes:
        order: 订单详情，详见**OrderInfo。
        has_more: 是否有更多。
        next_cursor: 分页游标，下次请求时填写到 cursor 以获取之后分页的记录。
        buy_list: 多企业购买信息**列表**，详见**BuyInfo。
    """

    order: JSONValue = Field(None, description="订单详情，详见**OrderInfo")
    has_more: JSONValue = Field(None, description="是否有更多")
    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写到 cursor 以获取之后分页的记录"
    )
    buy_list: JSONValue = Field(
        None, description="多企业购买信息**列表**，详见**BuyInfo"
    )


class ListActivedAccountBody(TypedDict, total=False):
    """获取企业的账号列表的 JSON 业务字段.

    Attributes:
        corp_id: 企业corpid。若为上下游场景，为上游企业corpid，协议字段 corpid，必填。
        limit: 返回的最大记录数，整型，最大值1000，默认值500。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    limit: Annotated[int, Field(le=1000)]
    cursor: str


class ListActivedAccountResponse(StatusResponse):
    """获取企业的账号列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        has_more: 是否结束。
        account_list: 已激活成员列表，已激活过期的也会返回。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    has_more: JSONValue = Field(None, description="是否结束")
    account_list: JSONValue = Field(
        None, description="已激活成员列表，已激活过期的也会返回"
    )


class ListOrderAccountBody(TypedDict, total=False):
    """获取订单中的账号列表的 JSON 业务字段.

    Attributes:
        order_id: 订单号，必填。
        limit: 返回的最大记录数，整型，最大值1000，默认值500。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    order_id: Required[str]
    limit: Annotated[int, Field(le=1000)]
    cursor: str


class ListOrderAccountResponse(StatusResponse):
    """获取订单中的账号列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录。
        has_more: 是否有更多。
        account_list: 账号列表。
    """

    next_cursor: JSONValue = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: JSONValue = Field(None, description="是否有更多")
    account_list: JSONValue = Field(None, description="账号列表")


class ListOrderBody(TypedDict, total=False):
    """获取订单列表的 JSON 业务字段.

    Attributes:
        corp_id: 企业id。若指定corpid且corpid为服务商测试企业，则返回的订单列表为测试订单列表。否则只返回正式订单列表，协议字段 corpid。
        start_time: 开始时间,下单时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
        end_time: 结束时间,下单时间。起始时间跟结束时间不能超过31天。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值1000，默认值500。
    """

    corp_id: Annotated[str, Field(alias="corpid")]
    start_time: int
    end_time: int
    cursor: str
    limit: Annotated[int, Field(le=1000)]


class ListOrderResponse(StatusResponse):
    """获取订单列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录。
        has_more: 是否有更多。
        order_list: 订单列表。
    """

    next_cursor: JSONValue = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: JSONValue = Field(None, description="是否有更多")
    order_list: JSONValue = Field(None, description="订单列表")


class NewOrderJobResultBody(TypedDict, total=False):
    """获取多企业新购订单提交结果的 JSON 业务字段.

    Attributes:
        job_id: 多企业新购任务id：不传：默认创建一个新任务。有传：必须为第一次调用后返回的jobid，可以通过该接口将该任务关联多个新企业的购买账号信息，协议字段 jobid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class NewOrderJobResultResponse(StatusResponse):
    """获取多企业新购订单提交结果的返回字段.

    Attributes:
        status: 订单创建结果。
        order_id: 订单号。
        fail_list: 下单失败的企业及原因。
    """

    status: JSONValue = Field(None, description="订单创建结果")
    order_id: JSONValue = Field(None, description="订单号")
    fail_list: JSONValue = Field(None, description="下单失败的企业及原因")


class PayJobResultBody(TypedDict, total=False):
    """获取订单支付结果的 JSON 业务字段.

    Attributes:
        job_id: 支付任务的jobid，协议字段 jobid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class PayJobResultResponse(StatusResponse):
    """获取订单支付结果的返回字段.

    Attributes:
        status: 支付任务结果。
        pay_job_result: 支付结果的信息，仅在支付失败时返回，详见**PayJobResult。
    """

    status: JSONValue = Field(None, description="支付任务结果")
    pay_job_result: JSONValue = Field(
        None, description="支付结果的信息，仅在支付失败时返回，详见**PayJobResult"
    )


class SetAutoActiveStatusBody(TypedDict, total=False):
    """设置企业的许可自动激活状态的 JSON 业务字段.

    Attributes:
        corp_id: 企业corpid，要求服务商为企业购买过接口许可，购买指支付完成，购买并退款成功包括在内，协议字段 corpid，必填。
        auto_active_status: 许可自动激活状态。0：关闭，1：打开，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    auto_active_status: Required[BinaryFlag]


class SubmitNewOrderJobBody(TypedDict, total=False):
    """提交多企业新购订单的 JSON 业务字段.

    Attributes:
        job_id: 多企业新购任务id：不传：默认创建一个新任务。有传：必须为第一次调用后返回的jobid，可以通过该接口将该任务关联多个新企业的购买账号信息，协议字段 jobid，必填。
        buyer_user_id: 下单人，服务商企业内成员的明文userid。该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员，协议字段 buyer_userid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    buyer_user_id: Required[Annotated[str, Field(alias="buyer_userid")]]


class SubmitOrderJobBody(TypedDict, total=False):
    """提交续期订单的 JSON 业务字段.

    Attributes:
        job_id: 任务id，若不传则默认创建一个新任务。若指定第一次调用后拿到jobid，可以通过该接口将jobid关联多个userid，协议字段 jobid，必填。
        buyer_user_id: 下单人，服务商企业内成员的明文userid。该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员，协议字段 buyer_userid，必填。
        account_duration: 账号购买时长，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    buyer_user_id: Required[Annotated[str, Field(alias="buyer_userid")]]
    account_duration: Required[AccountDuration]


class SubmitOrderJobResponse(StatusResponse):
    """提交续期订单的返回字段.

    Attributes:
        order_id: 订单号。
    """

    order_id: JSONValue = Field(None, description="订单号")


class SubmitPayJobBody(TypedDict, total=False):
    """提交余额支付订单任务的 JSON 业务字段.

    Attributes:
        payer_user_id: 支付人，服务商企业内成员的明文userid，用于充值账户的流水记录。该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员，协议字段 payer_userid，必填。
        order_id: 要使用充值账户余额支付的接口许可订单id，必填。
    """

    payer_user_id: Required[Annotated[str, Field(alias="payer_userid")]]
    order_id: Required[str]


class SubmitPayJobResponse(StatusResponse):
    """提交余额支付订单任务的返回字段.

    Attributes:
        job_id: 支付任务的jobid，协议字段 jobid。
    """

    job_id: JSONValue = Field(None, alias="jobid", description="支付任务的jobid")


class SupportPolicyQueryBody(TypedDict, total=False):
    """民生优惠条件查询的 JSON 业务字段.

    Attributes:
        corp_id: 企业id，支持加密和非加密的corpid，协议字段 corpid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]


class SupportPolicyQueryResponse(StatusResponse):
    """民生优惠条件查询的返回字段.

    Attributes:
        query_result: 查询结果。
        unsatisfied_reason: 被查询企业不符合减免条件的原因对应的错误码列表。
    """

    query_result: JSONValue = Field(None, description="查询结果")
    unsatisfied_reason: JSONValue = Field(
        None, description="被查询企业不符合减免条件的原因对应的错误码列表"
    )
