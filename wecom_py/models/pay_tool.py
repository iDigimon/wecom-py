"""企业微信 pay_tool 数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import (
    BinaryFlag,
    IntOption,
    JSONObject,
    RequestFields,
    UInt32,
    UInt64,
    max_utf8_bytes,
)
from ..core.models import StatusResponse as StatusResponse


class Discount(RequestFields, total=False):
    """应用购买优惠.

    Attributes:
        discount_type: 优惠方式。
        discount_amount: 固定优惠金额，单位为分。
        discount_ratio: 折后比例，单位为百分比。
        discount_remarks: 优惠说明。
    """

    discount_type: Required[IntOption[Literal[1, 2]]]
    discount_amount: Annotated[int, Field(ge=1, le=10000000)]
    discount_ratio: Annotated[int, Field(ge=10, le=99)]
    discount_remarks: Required[Annotated[str, Field(min_length=1), max_utf8_bytes(256)]]


class PurchaseItem(RequestFields, total=False):
    """应用购买明细.

    Attributes:
        suiteid: 套件标识。
        appid: 旧套件中的应用标识。
        edition_id: 版本标识。
        duration_days: 购买天数。
        take_effect_date: 生效日期，格式为 YYYYMMDD。
        user_count: 购买人数。
        total_price: 应用总价，单位为分。
        discount_info: 优惠配置。
    """

    suiteid: Required[Annotated[str, Field(min_length=1), max_utf8_bytes(64)]]
    appid: UInt32
    edition_id: Annotated[str, max_utf8_bytes(64)]
    duration_days: Annotated[int, Field(ge=1, le=1825)]
    take_effect_date: Annotated[str, Field(pattern=r"^[0-9]{8}$")]
    user_count: Annotated[int, Field(ge=1, le=1000000)]
    total_price: Annotated[int, Field(ge=1, le=5000000)]
    discount_info: Discount


class ApplicationPurchase(RequestFields, total=False):
    """按应用或推广方案购买.

    Attributes:
        order_type: 购买类型。
        buy_info_list: 购买明细。
        notify_custom_corp: 是否通知客户企业。
        case_id: 推广方案标识。
        promotion_edition_name: 推广版本名称。
        duration_days: 购买天数。
        take_effect_date: 生效日期。
    """

    order_type: Required[IntOption[Literal[0, 1, 2]]]
    buy_info_list: Annotated[list[PurchaseItem], Field(min_length=1, max_length=20)]
    notify_custom_corp: BinaryFlag
    case_id: str
    promotion_edition_name: str
    duration_days: Annotated[int, Field(ge=1, le=1825)]
    take_effect_date: Annotated[str, Field(pattern=r"^[0-9]{8}$")]


class ProductList(RequestFields, total=False):
    """按业务类型选择的商品详情.

    Attributes:
        third_app: 普通第三方应用。
        customized_app: 代开发应用。
        promotion_case: 推广方案。
    """

    third_app: ApplicationPurchase
    customized_app: ApplicationPurchase
    promotion_case: ApplicationPurchase


class GetInvoiceListResponse(StatusResponse):
    """获取发票列表的返回字段.

    Attributes:
        has_more: 是否有更多。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录。
        invoice_list: 发票列表。
    """

    has_more: Optional[int] = Field(None, description="是否有更多")
    next_cursor: Optional[str] = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    invoice_list: Optional[list[JSONObject]] = Field(None, description="发票列表")


class GetOrderDetailResponse(StatusResponse):
    """获取收款订单详情的返回字段.

    Attributes:
        pay_order: 订单详情。
    """

    pay_order: Optional[JSONObject] = Field(None, description="订单详情")


class GetOrderListResponse(StatusResponse):
    """获取收款订单列表的返回字段.

    Attributes:
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录。
        has_more: 是否还有更多数据。
        pay_order_list: 订单列表。
    """

    next_cursor: Optional[str] = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )
    has_more: Optional[int] = Field(None, description="是否还有更多数据")
    pay_order_list: Optional[list[JSONObject]] = Field(None, description="订单列表")


class OrderSignatureFields(TypedDict, total=False):
    """Order Signature Fields 字段.

    Attributes:
        nonce_str: 订单签名随机串。
        ts: 订单签名时间戳。
    """

    nonce_str: Annotated[str, max_utf8_bytes(32)]
    ts: UInt64


class OpenOrderBody(OrderSignatureFields, total=False):
    """收款订单的顶层业务参数，商品明细沿用对应产品的协议字段.

    Attributes:
        business_type: 订单业务类型。
        custom_corp_id: 客户企业 ID，代开发应用必填，最多 64 字节，协议字段 custom_corpid。
        pay_type: 支付方式取值范围：0-客户支付；1-服务商代支付；2-免支付。
        bank_receipt_media_id: 银行回单的素材标识。
        creator: 订单创建人的userid，设置的创建人需要有收银台收款的权限设置后，如果有「企业取消应用订单」、「应用订单确认失败提醒」的消息会推送给创建人，如果没有设置，则消息默认推送给服务商所有超管。
        product_list: 具体购买商品。
    """

    business_type: Required[IntOption[Literal[1, 2, 3]]]
    custom_corp_id: Annotated[str, Field(alias="custom_corpid"), max_utf8_bytes(64)]
    pay_type: Required[IntOption[Literal[0, 1, 2]]]
    bank_receipt_media_id: str
    creator: str
    product_list: Required[ProductList]


class OpenOrderResponse(StatusResponse):
    """创建收款订单的返回字段.

    Attributes:
        order_id: 收款订单号。
        order_url: 收款订单链接客户支付订单为订单支付链接，服务商代支付和免支付订单为订单确认链接。
        origin_price: 原价，单位分, 仅部分可以确定价格的请求下会返回。
        paid_price: 折后价，单位分, 仅部分可以确定价格的请求下会返回代开发应用的原价和折后价一致。
    """

    order_id: Optional[str] = Field(None, description="收款订单号")
    order_url: Optional[str] = Field(
        None,
        description="收款订单链接客户支付订单为订单支付链接，服务商代支付和免支付订单为订单确认链接",
    )
    origin_price: Optional[int] = Field(
        None, description="原价，单位分, 仅部分可以确定价格的请求下会返回"
    )
    paid_price: Optional[int] = Field(
        None,
        description="折后价，单位分, 仅部分可以确定价格的请求下会返回代开发应用的原价和折后价一致",
    )


class OrderIdBody(OrderSignatureFields):
    """Order Id Body 字段.

    Attributes:
        order_id: 订单号。
    """

    order_id: str


class GetInvoiceListBody(TypedDict, total=False):
    """Get Invoice List Body 字段.

    Attributes:
        start_time: 开始时间, 申请时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
        end_time: 结束时间, 申请时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值100，默认值50。
    """

    start_time: int
    end_time: int
    cursor: str
    limit: Annotated[int, Field(ge=0, le=100)]


class GetOrderListBody(OrderSignatureFields, total=False):
    """Get Order List Body 字段.

    Attributes:
        business_type: 订单业务类型。
        start_time: 起始时间。
        end_time: 结束时间。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用不填。
        limit: 分页，预期请求的数据量，取值范围 1 ~ 2000，必填。
    """

    business_type: UInt32
    start_time: UInt32
    end_time: UInt32
    cursor: str
    limit: Required[Annotated[int, Field(ge=1, le=2000)]]


class MarkInvoiceStatusRequestBody(TypedDict):
    """Mark Invoice Status Request Body 字段.

    Attributes:
        order_id: 要标记开票状态的订单号，最短长度 1。
        oper_user_id: 标记开票状态的操作人，操作人需要有「收银台-发票管理」的权限，协议字段 oper_userid，最短长度 1。
        invoice_status: 要标记的开票状态。1-已开具纸质发票，并邮寄给客户2-已开具电子发票，并发送至客户邮箱3-取消开具发票，取消后企业可再次申请若订单对应开票状态为已开票，此次标记将不生效。
        invoice_note: 填写开票备注，例如发票邮寄单号等，客户侧可见。不超过200字节。
    """

    order_id: Annotated[str, Field(min_length=1)]
    oper_user_id: Annotated[str, Field(alias="oper_userid", min_length=1)]
    invoice_status: Annotated[int, Field(ge=1, le=3)]
    invoice_note: Annotated[str, max_utf8_bytes(200)]


def _check_order(body: Mapping[str, Any]) -> None:
    """校验商品类型、客户企业和代付凭证.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    kind = body["business_type"]
    if kind == 2 and not body.get("custom_corpid"):
        raise ValueError("Customized orders require custom_corp_id")
    if body["pay_type"] == 1 and not body.get("bank_receipt_media_id"):
        raise ValueError("Provider payments require bank_receipt_media_id")
    key = {1: "third_app", 2: "customized_app", 3: "promotion_case"}[kind]
    product = body["product_list"].get(key)
    if not product:
        raise ValueError(f"Missing product_list.{key}")
    needs_duration = product["order_type"] in (0, 2)
    if kind == 3:
        if not product.get("case_id") or not product.get("promotion_edition_name"):
            raise ValueError(
                "Promotion orders require case_id and promotion_edition_name"
            )
        if needs_duration and not product.get("duration_days"):
            raise ValueError("A purchase or renewal requires duration_days")
        return
    if not product.get("buy_info_list"):
        raise ValueError("Application orders require buy_info_list")
    for item in product["buy_info_list"]:
        if kind == 1 and not item.get("edition_id"):
            raise ValueError("Third-party orders require edition_id")
        if kind == 1 and "discount_info" in item:
            discount = item["discount_info"]
            if discount["discount_type"] == 1:
                if not discount.get("discount_amount"):
                    raise ValueError("Fixed discounts require discount_amount")
                if product["order_type"] != 0 and not body.get("custom_corpid"):
                    raise ValueError(
                        "Fixed discounts on existing orders require custom_corp_id"
                    )
            elif not discount.get("discount_ratio"):
                raise ValueError("Percentage discounts require discount_ratio")
        if kind == 2 and not item.get("total_price"):
            raise ValueError("Customized orders require total_price")
        if needs_duration and not item.get("duration_days"):
            raise ValueError("A purchase or renewal requires duration_days")
