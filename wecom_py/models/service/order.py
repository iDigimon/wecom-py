"""服务商订单、试用与账户余额的数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONObject, StatusResponse


class GetAccountBalanceResponse(StatusResponse):
    """充值账户余额查询的返回字段.

    Attributes:
        balance: 充值账户余额，单位为分。
    """

    balance: Optional[StrictInt] = Field(None, description="充值账户余额，单位为分")


class GetOrderBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段.

    Attributes:
        order_id: 订单号，协议字段 orderid，必填。
    """

    order_id: Required[Annotated[str, Field(alias="orderid")]]


class GetOrderListBody(TypedDict, total=False):
    """获取订单列表的 JSON 业务字段.

    Attributes:
        start_time: 起始时间，UNIX时间戳，必填。
        end_time: 终止时间，UNIX时间戳，必填。
        test_mode: 指定拉取正式或测试授权的订单。默认值为0，其中 0-正式授权，1-测试授权。
    """

    start_time: Required[int]
    end_time: Required[int]
    test_mode: BinaryFlag


class GetOrderListResponse(StatusResponse):
    """获取订单列表的返回字段.

    Attributes:
        order_list: 订单列表。
    """

    order_list: Optional[list[JSONObject]] = Field(None, description="订单列表")


class GetOrderResponse(StatusResponse):
    """获取订单详情的返回字段.

    Attributes:
        order_id: 订单号，协议字段 orderid。
        order_status: 订单状态。
        order_type: 订单类型。
        paid_corp_id: 客户企业的corpid，协议字段 paid_corpid。
        operator_id: 下单操作人员userid。
        suite_id: 应用id，协议字段 suiteid。
        app_id: 套件应用id（仅旧套件有该字段），协议字段 appid。
        edition_id: 购买版本ID。
        edition_name: 购买版本名字。
        price: 应付价格，单位分。
        user_count: 购买的人数。
        order_period: 购买的时长，单位为天。
        order_time: 下单时间（UNIX时间戳）。
        paid_time: 付款时间（UNIX时间戳）。
        begin_time: 购买生效期的开始时间（UNIX时间戳）。
        end_time: 购买生效期的结束时间（UNIX时间戳）。
        order_from: 下单来源。
        operator_corp_id: 下单方corpid，协议字段 operator_corpid。
        service_share_amount: 服务商分成金额，单位分。
        platform_share_amount: 平台分成金额，单位分。
        dealer_share_amount: 代理商分成金额，单位分。
        dealer_corp_info: 渠道商信息（仅当有渠道商报备后才会有此字段）。
    """

    order_id: Optional[str] = Field(None, alias="orderid", description="订单号")
    order_status: Optional[StrictInt] = Field(None, description="订单状态")
    order_type: Optional[StrictInt] = Field(None, description="订单类型")
    paid_corp_id: Optional[str] = Field(
        None, alias="paid_corpid", description="客户企业的corpid"
    )
    operator_id: Optional[str] = Field(None, description="下单操作人员userid")
    suite_id: Optional[str] = Field(None, alias="suiteid", description="应用id")
    app_id: Optional[Union[StrictInt, str]] = Field(
        None, alias="appid", description="套件应用id（仅旧套件有该字段）"
    )
    edition_id: Optional[str] = Field(None, description="购买版本ID")
    edition_name: Optional[str] = Field(None, description="购买版本名字")
    price: Optional[StrictInt] = Field(None, description="应付价格，单位分")
    user_count: Optional[StrictInt] = Field(None, description="购买的人数")
    order_period: Optional[StrictInt] = Field(None, description="购买的时长，单位为天")
    order_time: Optional[StrictInt] = Field(None, description="下单时间（UNIX时间戳）")
    paid_time: Optional[StrictInt] = Field(None, description="付款时间（UNIX时间戳）")
    begin_time: Optional[StrictInt] = Field(
        None, description="购买生效期的开始时间（UNIX时间戳）"
    )
    end_time: Optional[StrictInt] = Field(
        None, description="购买生效期的结束时间（UNIX时间戳）"
    )
    order_from: Optional[StrictInt] = Field(None, description="下单来源")
    operator_corp_id: Optional[str] = Field(
        None, alias="operator_corpid", description="下单方corpid"
    )
    service_share_amount: Optional[StrictInt] = Field(
        None, description="服务商分成金额，单位分"
    )
    platform_share_amount: Optional[StrictInt] = Field(
        None, description="平台分成金额，单位分"
    )
    dealer_share_amount: Optional[StrictInt] = Field(
        None, description="代理商分成金额，单位分"
    )
    dealer_corp_info: Optional[JSONObject] = Field(
        None, description="渠道商信息（仅当有渠道商报备后才会有此字段）"
    )


class ProlongTryBody(TypedDict, total=False):
    """延长试用期的 JSON 业务字段.

    Attributes:
        buyer_corp_id: 购买方corpid，协议字段 buyer_corpid，必填。
        prolong_days: 延长天数，必填。
        app_id: 仅旧套件需要填此参数，协议字段 appid。
    """

    buyer_corp_id: Required[Annotated[str, Field(alias="buyer_corpid")]]
    prolong_days: Required[int]
    app_id: Annotated[int, Field(alias="appid")]


class ProlongTryResponse(StatusResponse):
    """延长试用期的返回字段.

    Attributes:
        try_end_time: 延长后的试用到期时间（UNIX时间戳）。
    """

    try_end_time: Optional[StrictInt] = Field(
        None, description="延长后的试用到期时间（UNIX时间戳）"
    )
