"""接口许可订单、续期与支付任务的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import AfterValidator, Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)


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
        job_id: 首次创建多企业新购任务时可省略。继续添加购买信息时传入首次返回的任务 ID，协议字段 jobid。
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

    job_id: Optional[str] = Field(
        None,
        alias="jobid",
        description="多企业新购任务id，当请求包中未指定jobid时，会生成一个新的jobid返回",
    )
    invalid_list: Optional[list[JSONObject]] = Field(
        None, description="不合法的新购信息列表，详见**InvalidInfo"
    )


class CreateNewOrderResponse(StatusResponse):
    """下单购买账号的返回字段.

    Attributes:
        order_id: 订单号。
    """

    order_id: Optional[str] = Field(None, description="订单号")


class CreateRenewOrderJobBody(TypedDict, total=False):
    """创建续期任务的 JSON 业务字段.

    Attributes:
        corp_id: 企业id，协议字段 corpid，必填。
        account_list: 续期的账号列表，每次最多1000个。同一个jobid最多关联1000000个基础账号跟1000000个互通账号，必填。
        job_id: 首次创建续期任务时可省略。继续添加续期成员时传入首次返回的任务 ID，协议字段 jobid。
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

    job_id: Optional[str] = Field(
        None,
        alias="jobid",
        description="任务id，请求包中未指定jobid时，会生成一个新的jobid返回",
    )
    invalid_account_list: Optional[list[JSONObject]] = Field(
        None, description="不合法的续期账号列表"
    )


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

    order: Optional[JSONObject] = Field(None, description="订单详情")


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

    order: Optional[JSONObject] = Field(None, description="订单详情，详见**OrderInfo")
    has_more: Optional[StrictInt] = Field(None, description="是否有更多")
    next_cursor: Optional[str] = Field(
        None, description="分页游标，下次请求时填写到 cursor 以获取之后分页的记录"
    )
    buy_list: Optional[list[JSONObject]] = Field(
        None, description="多企业购买信息**列表**，详见**BuyInfo"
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

    next_cursor: Optional[str] = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: Optional[StrictInt] = Field(None, description="是否有更多")
    account_list: Optional[list[JSONObject]] = Field(None, description="账号列表")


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

    next_cursor: Optional[str] = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: Optional[StrictInt] = Field(None, description="是否有更多")
    order_list: Optional[list[JSONObject]] = Field(None, description="订单列表")


class NewOrderJobResultBody(TypedDict, total=False):
    """获取多企业新购订单提交结果的 JSON 业务字段.

    Attributes:
        job_id: 查询已提交的多企业新购任务时使用的任务 ID，协议字段 jobid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class NewOrderJobResultResponse(StatusResponse):
    """获取多企业新购订单提交结果的返回字段.

    Attributes:
        status: 订单创建结果。
        order_id: 订单号。
        fail_list: 下单失败的企业及原因。
    """

    status: Optional[StrictInt] = Field(None, description="订单创建结果")
    order_id: Optional[str] = Field(None, description="订单号")
    fail_list: Optional[list[JSONObject]] = Field(
        None, description="下单失败的企业及原因"
    )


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

    status: Optional[StrictInt] = Field(None, description="支付任务结果")
    pay_job_result: Optional[JSONObject] = Field(
        None, description="支付结果的信息，仅在支付失败时返回，详见**PayJobResult"
    )


class SubmitNewOrderJobBody(TypedDict, total=False):
    """提交多企业新购订单的 JSON 业务字段.

    Attributes:
        job_id: 创建多企业新购任务时返回的任务 ID，协议字段 jobid，必填。
        buyer_user_id: 下单人，服务商企业内成员的明文userid。该userid必须登录过企业微信，并且企业微信已绑定微信，且必须为服务商企业内具有“购买接口许可”权限的管理员，协议字段 buyer_userid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    buyer_user_id: Required[Annotated[str, Field(alias="buyer_userid")]]


class SubmitOrderJobBody(TypedDict, total=False):
    """提交续期订单的 JSON 业务字段.

    Attributes:
        job_id: 创建续期任务时返回的任务 ID，协议字段 jobid，必填。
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

    order_id: Optional[str] = Field(None, description="订单号")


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

    job_id: Optional[str] = Field(None, alias="jobid", description="支付任务的jobid")
