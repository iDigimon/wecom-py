"""企业微信 external_pay 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, RequestFields, max_utf8_bytes
from ..core.models import StatusResponse as StatusResponse


class MerchantScope(RequestFields, total=False):
    """允许使用收款商户号的范围.

    Attributes:
        user: 成员 UserID 列表。
        partyid: 部门 ID 列表。
        tagid: 标签 ID 列表。
    """

    user: list[str]
    partyid: list[int]
    tagid: list[int]


class GetBillListBody(TypedDict, total=False):
    """获取对外收款记录的 JSON 业务字段.

    Attributes:
        begin_time: 收款记录开始时间戳，单位为秒，必填。
        end_time: 收款记录结束时间戳，单位为秒，必填。
        payee_user_id: 企业收款成员userid，不填则为全部成员，协议字段 payee_userid。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值1000。
    """

    begin_time: Required[int]
    end_time: Required[int]
    payee_user_id: Annotated[str, Field(alias="payee_userid")]
    cursor: str
    limit: Annotated[int, Field(le=1000)]


class GetBillListResponse(StatusResponse):
    """获取对外收款记录的返回字段.

    Attributes:
        next_cursor: 分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段。
        bill_list: 交易单详情列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    bill_list: Optional[list[JSONObject]] = Field(None, description="交易单详情列表")


class GetFundFlowBody(TypedDict, total=False):
    """获取资金流水的 JSON 业务字段.

    Attributes:
        begin_time: 资金流水记录开始时间，必填。
        end_time: 资金流水记录结束时间，必填。
        mch_id: 商户号ID，若不填写则拉取所有商户号的资金流水。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，默认值100，最大不超过200。
    """

    begin_time: Required[int]
    end_time: Required[int]
    mch_id: str
    cursor: str
    limit: Annotated[int, Field(le=200)]


class GetFundFlowResponse(StatusResponse):
    """获取资金流水的返回字段.

    Attributes:
        next_cursor: 分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段。
        fund_flow_list: 资金流水记录列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    fund_flow_list: Optional[list[JSONObject]] = Field(
        None, description="资金流水记录列表"
    )


class GetPaymentInfoBody(TypedDict, total=False):
    """获取收款项目的商户单号的 JSON 业务字段.

    Attributes:
        payment_id: 收款项目单号。在中返回，必填。
    """

    payment_id: Required[str]


class GetPaymentInfoResponse(StatusResponse):
    """获取收款项目的商户单号的返回字段.

    Attributes:
        bill_list: 收款账单列表。
        out_trade_no_list: 本次支付对应的收款单号列表。
    """

    bill_list: Optional[list[JSONObject]] = Field(None, description="bill_list")
    out_trade_no_list: Optional[list[str]] = Field(
        None, description="本次支付对应的收款单号列表"
    )


class GetMerchantBody(TypedDict, total=False):
    """查询商户号详情的 JSON 业务字段.

    Attributes:
        mch_id: 微信支付商户号,不超过32字节，必填。
    """

    mch_id: Required[Annotated[str, max_utf8_bytes(32)]]


class GetMerchantResponse(StatusResponse):
    """查询商户号详情的返回字段.

    Attributes:
        bind_status: 商户号绑定状态。
        mch_id: 微信支付商户号,不超过32字节。
        merchant_name: 微信支付商户号全称，不超过50字节。
        allow_use_scope: 该商户号使用范围，仅当商户号已绑定时才返回。
    """

    bind_status: Optional[StrictInt] = Field(None, description="商户号绑定状态")
    mch_id: Optional[str] = Field(None, description="微信支付商户号,不超过32字节")
    merchant_name: Optional[str] = Field(
        None, description="微信支付商户号全称，不超过50字节"
    )
    allow_use_scope: Optional[JSONObject] = Field(
        None, description="该商户号使用范围，仅当商户号已绑定时才返回"
    )


class SetMchUseScopeBody(TypedDict, total=False):
    """设置商户号使用范围的 JSON 业务字段.

    Attributes:
        mch_id: 微信支付商户号,不超过32字节，必填。
        allow_use_scope: 该商户号使用范围，仅当商户号已绑定时才返回，必填。
    """

    mch_id: Required[Annotated[str, max_utf8_bytes(32)]]
    allow_use_scope: Required[MerchantScope]
