"""企业微信 advanced_api 数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import IntOption, JSONObject, JSONValue, RequestFields
from ..core.models import StatusResponse as StatusResponse


class EditionPeriod(RequestFields, total=False):
    """接口版本的有效期.

    Attributes:
        begin_time: 生效时间戳。
        end_time: 到期时间戳。
    """

    begin_time: int
    end_time: int


class ArchivePurchase(RequestFields, total=False):
    """存档接口的购买配置.

    Attributes:
        edition: 购买的版本。
        old_edition: 变更前的版本。
        purchase_count: 购买数量。
        take_effect_time: 生效时间戳。
        old_edition_info: 原版本有效期。
        target_edition_info: 目标版本有效期。
    """

    edition: int
    old_edition: int
    purchase_count: int
    take_effect_time: int
    old_edition_info: EditionPeriod
    target_edition_info: EditionPeriod


class CancelOrderBody(TypedDict, total=False):
    """取消订单的 JSON 业务字段.

    Attributes:
        order_id: 订单id，必填。
    """

    order_id: Required[str]


class CreateOrderBody(TypedDict, total=False):
    """为企业下单购买高级接口的 JSON 业务字段.

    Attributes:
        advanced_api_type: 购买的高级接口类型。1：会话内容数据接口 2：文件内容存档接口。
        custom_corp_id: 客户企业id，协议字段 custom_corpid，必填。
        buyer_user_id: 下单人。服务商企业内成员的明文userid。必须为服务商企业内具有“购买高级接口”或者“高级接口管理”权限的成员。最终也支持由其他人支付，协议字段 buyer_userid，必填。
        order_type: 订单类型。0-新购、1-增购、2-续期、3-升级。企业未购买过，默认新购。文件内容存档接口暂不支持升级类型订单。
        chat_archive_api: advanced_api_type 为 1 时必填。会话内容存档的购买配置。
        doc_archive_api: advanced_api_type 为 2 时必填。按文件内容存档订单协议填写，嵌套键保持原名。
    """

    advanced_api_type: IntOption[Literal[1, 2]]
    custom_corp_id: Required[Annotated[str, Field(alias="custom_corpid")]]
    buyer_user_id: Required[Annotated[str, Field(alias="buyer_userid")]]
    order_type: IntOption[Literal[0, 1, 2, 3]]
    chat_archive_api: ArchivePurchase
    doc_archive_api: JSONObject


class CreateOrderResponse(StatusResponse):
    """为企业下单购买高级接口的返回字段.

    Attributes:
        order_id: 订单号。
    """

    order_id: JSONValue = Field(None, description="订单号")


class GetCorpBuyInfoBody(TypedDict, total=False):
    """获取企业已购信息的 JSON 业务字段.

    Attributes:
        advanced_api_type: 购买的高级接口类型，1：会话内容数据接口，2：文件内容存档接口，必填。
        custom_corp_id: 客户企业id，协议字段 custom_corpid，必填。
    """

    advanced_api_type: Required[IntOption[Literal[1, 2]]]
    custom_corp_id: Required[Annotated[str, Field(alias="custom_corpid")]]


class GetCorpBuyInfoResponse(StatusResponse):
    """获取企业已购信息的返回字段.

    Attributes:
        chat_archive_api_buy_info: “会话内容数据接口”的购买信息, advanced_api_type为1时返回。
        doc_acthive_api_buy_info: 企业文档相关高级接口的购买情况。
        doc_archive_api_buy_info: 文件内容存档接口的购买信息。
    """

    chat_archive_api_buy_info: JSONValue = Field(
        None, description="“会话内容数据接口”的购买信息, advanced_api_type为1时返回"
    )
    doc_acthive_api_buy_info: JSONValue = Field(
        None, description="doc_acthive_api_buy_info"
    )
    doc_archive_api_buy_info: Optional[JSONObject] = Field(
        None, description="文件内容存档接口的购买信息"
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
        order: 参考Order结构说明。
    """

    order: JSONValue = Field(None, description="参考Order结构说明")


class ListOrderBody(TypedDict, total=False):
    """获取订单列表的 JSON 业务字段.

    Attributes:
        custom_corp_id: 客户企业id，协议字段 custom_corpid。
        start_time: 开始时间,下单时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
        end_time: 结束时间,下单时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。查询出来的订单下单时间为[start_time, end_time)。
        advanced_api_type: 购买的高级接口类型，1：会话内容数据接口，2：文件内容存档接口，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值1000，默认值500。
    """

    custom_corp_id: Annotated[str, Field(alias="custom_corpid")]
    start_time: int
    end_time: int
    advanced_api_type: Required[IntOption[Literal[1, 2]]]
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


class SubmitPayBody(TypedDict, total=False):
    """使用余额支付订单的 JSON 业务字段.

    Attributes:
        payer_user_id: 支付人，服务商企业内成员的明文userid，用于充值账户的流水记录。必须为服务商企业内具有“购买高级接口”或者“高级接口管理”权限的成员，协议字段 payer_userid，必填。
        order_id: 要使用充值账户余额支付的订单id，必填。
    """

    payer_user_id: Required[Annotated[str, Field(alias="payer_userid")]]
    order_id: Required[str]


def _check_archive_order(body: Mapping[str, Any]) -> None:
    """按存档接口类型检查订单明细.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    kind = body.get("advanced_api_type")
    if kind == 1 and not body.get("chat_archive_api"):
        raise ValueError("chat_archive_api is required for archive type 1")
    if kind == 2 and not body.get("doc_archive_api"):
        raise ValueError("doc_archive_api is required for archive type 2")
