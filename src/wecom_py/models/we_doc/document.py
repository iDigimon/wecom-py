"""企业微信 we_doc.document 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class BatchUpdateBody(TypedDict, total=False):
    """编辑文档内容的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        version: 操作的文档版本, 该参数可以通过获取文档内容接口获得。操作后文档版本将更新一版。要更新的文档版本与最新文档版本相差不能超过100个。
        requests: 更新操作列表，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    version: int
    requests: Required[list[JSONObject]]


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
