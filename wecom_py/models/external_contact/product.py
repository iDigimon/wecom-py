"""客户联系商品图册的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    JSONObject,
    RequestFields,
    StatusResponse,
    max_utf8_bytes,
)
from .content import CustomerImage


class AlbumAttachment(RequestFields, total=False):
    """商品图册附件.

    Attributes:
        type: 附件类型。
        image: 商品图片。
    """

    type: str
    image: CustomerImage


class AddProductAlbumBody(TypedDict, total=False):
    """创建商品图册的 JSON 业务字段.

    Attributes:
        description: 商品的名称、特色等;不超过300个字，必填。
        price: 商品的价格，单位为分；最大不超过5万元，必填。
        product_sn: 商品编码；不超过128个字节；只能输入数字和字母。
        attachments: 附件类型，仅支持image，最多不超过9个附件，必填。
    """

    description: Required[str]
    price: Required[int]
    product_sn: Annotated[str, max_utf8_bytes(128)]
    attachments: Required[list[AlbumAttachment]]


class AddProductAlbumResponse(StatusResponse):
    """创建商品图册的返回字段.

    Attributes:
        product_id: 商品id。
    """

    product_id: Optional[str] = Field(None, description="商品id")


class DeleteProductAlbumBody(TypedDict, total=False):
    """删除商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品id，必填。
    """

    product_id: Required[str]


class GetProductAlbumBody(TypedDict, total=False):
    """获取商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品id，必填。
    """

    product_id: Required[str]


class GetProductAlbumListBody(TypedDict, total=False):
    """获取商品图册列表的 JSON 业务字段.

    Attributes:
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    limit: int
    cursor: str


class GetProductAlbumListResponse(StatusResponse):
    """获取商品图册列表的返回字段.

    Attributes:
        next_cursor: 用于分页查询的游标，字符串类型，用于下一次调用。
        product_list: 商品列表。
    """

    next_cursor: Optional[str] = Field(
        None, description="用于分页查询的游标，字符串类型，用于下一次调用"
    )
    product_list: Optional[list[JSONObject]] = Field(None, description="商品列表")


class GetProductAlbumResponse(StatusResponse):
    """获取商品图册的返回字段.

    Attributes:
        product: 商品详情。
    """

    product: Optional[JSONObject] = Field(None, description="商品详情")


class UpdateProductAlbumBody(TypedDict, total=False):
    """编辑商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品id，必填。
        description: 商品的名称、特色等;不超过300个字。
        price: 商品的价格，单位为分；最大不超过5万元。
        product_sn: 商品编码；不超过128个字节；只能输入数字和字母。
        attachments: 附件类型，仅支持image，最多不超过9个附件。
    """

    product_id: Required[str]
    description: str
    price: int
    product_sn: Annotated[str, max_utf8_bytes(128)]
    attachments: list[AlbumAttachment]
