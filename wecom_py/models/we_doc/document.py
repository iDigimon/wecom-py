"""企业微信 we_doc.document 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, RequestFields, UInt32
from ...core.models import StatusResponse as StatusResponse


class TextLocation(RequestFields, total=False):
    """文档中的插入位置.

    Attributes:
        index: 必填。文档位置索引。
    """

    index: Required[int]


class TextRange(RequestFields, total=False):
    """文档内容范围.

    Attributes:
        start_index: 必填。起始索引。
        length: 必填。选取的长度。
    """

    start_index: Required[int]
    length: Required[int]


class TextStyle(RequestFields, total=False):
    """文档文字格式.

    Attributes:
        blod: 是否加粗，保留协议拼写。
        color: 文字颜色。
        background_color: 背景颜色。
    """

    blod: bool
    color: str
    background_color: str


class TextEdit(RequestFields, total=False):
    """文档的一项内容编辑.

    Attributes:
        text: 插入或替换的文本。
        location: 插入位置。
        range: 操作范围。
        ranges: 替换范围列表。
        image_id: 上传图片返回的地址。
        width: 图片宽度，单位为像素。
        height: 图片高度，单位为像素。
        rows: 表格行数。
        cols: 表格列数。
        text_property: 要应用的文字格式。
    """

    text: str
    location: TextLocation
    range: TextRange
    ranges: list[TextRange]
    image_id: str
    width: int
    height: int
    rows: int
    cols: int
    text_property: TextStyle


class DocumentEdit(RequestFields, total=False):
    """文档批量更新中的单个操作.

    Attributes:
        replace_text: 替换文本。
        insert_text: 插入文本。
        delete_content: 删除指定内容。
        insert_image: 插入图片。
        insert_page_break: 插入分页符。
        insert_table: 插入表格。
        insert_paragraph: 插入段落。
        update_text_property: 修改文字格式。
    """

    replace_text: TextEdit
    insert_text: TextEdit
    delete_content: TextEdit
    insert_image: TextEdit
    insert_page_break: TextEdit
    insert_table: TextEdit
    insert_paragraph: TextEdit
    update_text_property: TextEdit


class BatchUpdateBody(TypedDict, total=False):
    """编辑文档内容的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        version: 操作的文档版本, 该参数可以通过获取文档内容接口获得。操作后文档版本将更新一版。要更新的文档版本与最新文档版本相差不能超过100个。
        requests: 按顺序执行的编辑操作，例如 [{"insert_text": {"location": {"index": 1}, "text": "你好"}}]，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    version: UInt32
    requests: Required[list[DocumentEdit]]


class GetBody(TypedDict, total=False):
    """获取文档数据的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetResponse(StatusResponse):
    """获取文档数据的返回字段.

    Attributes:
        version: 文档版本。
        document: 文档内容根节点，详见Node。
    """

    version: Optional[int] = Field(None, description="文档版本")
    document: JSONValue = Field(None, description="文档内容根节点，详见Node")
