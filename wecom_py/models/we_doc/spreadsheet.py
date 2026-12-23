"""企业微信 we_doc.spreadsheet 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue, RequestFields, StatusResponse


class Cell(RequestFields, total=False):
    """电子表格单元格.

    Attributes:
        cell_value: 根据单元格类型填写的值。
        cell_format: 格式设置。
    """

    cell_value: JSONObject
    cell_format: JSONObject


class GridRow(RequestFields, total=False):
    """电子表格行.

    Attributes:
        values: 从左到右的单元格。
    """

    values: list[Cell]


class GridData(RequestFields, total=False):
    """写入区域内的数据.

    Attributes:
        start_row: 起始行，从 0 计算。
        start_column: 起始列，从 0 计算。
        rows: 依次写入的行。
    """

    start_row: int
    start_column: int
    rows: list[GridRow]


class AddSheet(RequestFields, total=False):
    """新增工作表.

    Attributes:
        title: 工作表名称。
        row_count: 初始行数。
        column_count: 初始列数。
    """

    title: str
    row_count: int
    column_count: int


class DeleteSheet(RequestFields, total=False):
    """删除工作表.

    Attributes:
        sheet_id: 必填。目标工作表标识。
    """

    sheet_id: Required[str]


class UpdateRange(RequestFields, total=False):
    """写入工作表中的一块区域.

    Attributes:
        sheet_id: 必填。目标工作表标识。
        grid_data: 必填。区域起点和内容。
    """

    sheet_id: Required[str]
    grid_data: Required[GridData]


class DeleteDimension(RequestFields, total=False):
    """删除连续行或列.

    Attributes:
        sheet_id: 目标工作表标识。
        dimension: 按行或列删除。
        start_index: 起始序号，从 1 计算。
        end_index: 终止序号，从 1 计算。
    """

    sheet_id: str
    dimension: str
    start_index: int
    end_index: int


class SpreadsheetEdit(RequestFields, total=False):
    """表格批量更新中的操作.

    Attributes:
        add_sheet_request: 新增工作表。
        delete_sheet_request: 删除工作表。
        update_range_request: 写入单元格。
        delete_dimension_request: 删除连续行列。
    """

    add_sheet_request: AddSheet
    delete_sheet_request: DeleteSheet
    update_range_request: UpdateRange
    delete_dimension_request: DeleteDimension


class BatchUpdateBody(TypedDict, total=False):
    """编辑表格内容的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        requests: 更新操作列表，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    requests: Required[list[SpreadsheetEdit]]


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
