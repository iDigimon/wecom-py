"""企业微信 we_doc.spreadsheet 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue, StatusResponse


class BatchUpdateBody(TypedDict, total=False):
    """编辑表格内容的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        requests: 更新操作列表，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    requests: Required[list[JSONObject]]


class BatchUpdateResponse(StatusResponse):
    """编辑表格内容的返回字段.

    Attributes:
        data: 工作表数据。
    """

    data: JSONValue = Field(None, description="data")


class GetSheetPropertiesBody(TypedDict, total=False):
    """获取表格行列信息的 JSON 业务字段.

    Attributes:
        doc_id: 在线表格的docid，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetSheetPropertiesResponse(StatusResponse):
    """获取表格行列信息的返回字段.

    Attributes:
        properties: 工作表属性。
    """

    properties: JSONValue = Field(None, description="工作表属性")


class GetSheetRangeDataBody(TypedDict, total=False):
    """获取表格数据的 JSON 业务字段.

    Attributes:
        doc_id: 在线表格唯一标识，协议字段 docid，必填。
        sheet_id: 工作表ID，工作表的唯一标识，必填。
        range: 查询的范围，格式遵循，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    range: Required[str]


class GetSheetRangeDataResponse(StatusResponse):
    """获取表格数据的返回字段.

    Attributes:
        data: 工作表数据。
    """

    data: JSONValue = Field(None, description="data")
