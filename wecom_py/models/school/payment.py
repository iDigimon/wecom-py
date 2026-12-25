"""学生缴费与订单的数据模型."""

from typing import Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class GetPaymentResultBody(TypedDict, total=False):
    """获取学生付款结果的 JSON 业务字段.

    Attributes:
        payment_id: 收款项目id，由jssdk的 或者小程序的返回，必填。
    """

    payment_id: Required[str]


class GetPaymentResultResponse(StatusResponse):
    """获取学生付款结果的返回字段.

    Attributes:
        project_name: 缴费项目名称。
        amount: 交易金额信息。
        payment_result: 学生付款信息列表，详情见PayInfo说明。
    """

    project_name: Optional[str] = Field(None, description="project_name")
    amount: Optional[StrictInt] = Field(None, description="amount")
    payment_result: Optional[list[JSONObject]] = Field(
        None, description="学生付款信息列表，详情见PayInfo说明"
    )


class GetTradeBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段.

    Attributes:
        payment_id: 发起班级收款时返回的收款项目 ID，必填。
        trade_no: 查询学生付款结果时返回的订单号，必填。
    """

    payment_id: Required[str]
    trade_no: Required[str]


class GetTradeResponse(StatusResponse):
    """获取订单详情的返回字段.

    Attributes:
        transaction_id: 微信交易单号。
        pay_time: 交易时间。
    """

    transaction_id: Optional[str] = Field(None, description="微信交易单号")
    pay_time: Optional[StrictInt] = Field(None, description="交易时间")
