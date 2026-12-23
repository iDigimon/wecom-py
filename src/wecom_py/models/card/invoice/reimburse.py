"""企业微信 card.invoice.reimburse 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONValue, RequestFields
from ....core.models import StatusResponse as StatusResponse


class InvoiceItem(RequestFields, total=False):
    """待查询或核销的发票.

    Attributes:
        card_id: 必填。发票卡券标识。
        encrypt_code: 必填。加密发票码。
    """

    card_id: Required[str]
    encrypt_code: Required[str]


class GetInvoiceInfoBody(TypedDict, total=False):
    """查询电子发票的 JSON 业务字段.

    Attributes:
        card_id: 发票id，必填。
        encrypt_code: 加密code，必填。
    """

    card_id: Required[str]
    encrypt_code: Required[str]


class GetInvoiceInfoResponse(StatusResponse):
    """查询电子发票的返回字段.

    Attributes:
        card_id: 发票id。
        begin_time: 发票有效期开始时间。
        end_time: 发票有效期结束时间。
        open_id: 发票关联的用户 OpenID，协议字段 openid。
        type: 发票类型。
        payee: 发票收款方。
        detail: 发票详情。
        user_info: 用户资料。
    """

    card_id: JSONValue = Field(None, description="card_id")
    begin_time: JSONValue = Field(None, description="begin_time")
    end_time: JSONValue = Field(None, description="end_time")
    open_id: JSONValue = Field(None, alias="openid", description="openid")
    type: JSONValue = Field(None, description="type")
    payee: JSONValue = Field(None, description="payee")
    detail: JSONValue = Field(None, description="detail")
    user_info: JSONValue = Field(None, description="user_info")


class GetInvoiceInfoBatchBody(TypedDict, total=False):
    """批量查询电子发票的 JSON 业务字段.

    Attributes:
        item_list: 发票列表，必填。
    """

    item_list: Required[list[InvoiceItem]]


class GetInvoiceInfoBatchResponse(StatusResponse):
    """批量查询电子发票的返回字段.

    Attributes:
        item_list: 发票列表。
    """

    item_list: JSONValue = Field(None, description="item_list")


class UpdateInvoiceStatusBody(TypedDict, total=False):
    """更新发票状态的 JSON 业务字段.

    Attributes:
        card_id: 发票id，必填。
        encrypt_code: 加密code，必填。
        reimburse_status: 发票报销状态，必填。
    """

    card_id: Required[str]
    encrypt_code: Required[str]
    reimburse_status: Required[str]


class UpdateStatusBatchBody(TypedDict, total=False):
    """批量更新发票状态的 JSON 业务字段.

    Attributes:
        open_id: 用户openid，可用获取，协议字段 openid，必填。
        reimburse_status: 发票报销状态，必填。
        invoice_list: 发票列表，必须全部属于同一个openid，必填。
    """

    open_id: Required[Annotated[str, Field(alias="openid")]]
    reimburse_status: Required[str]
    invoice_list: Required[list[InvoiceItem]]
