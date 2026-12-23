"""企业微信 we_doc.smart_sheet.smart_sheet 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


class AddFieldGroupBody(TypedDict, total=False):
    """添加编组的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 表格ID，必填。
        name: 编组名称，不能和已有名称重复，必填。
        children: 编组内容。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    name: Required[str]
    children: list[JSONObject]


class AddFieldGroupResponse(StatusResponse):
    """添加编组的返回字段.

    Attributes:
        field_group: 编组。
    """

    field_group: Optional[JSONObject] = Field(None, description="编组")


class AddFieldsBody(TypedDict, total=False):
    """添加字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 表格ID，必填。
        fields: 字段详情，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    fields: Required[list[JSONObject]]


class AddFieldsResponse(StatusResponse):
    """添加字段的返回字段.

    Attributes:
        fields: 字段详情。
    """

    fields: JSONValue = Field(None, description="字段详情")


class AddRecordsBody(TypedDict, total=False):
    """添加记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        key_type: 返回记录中单元格的key类型，默认用标题。
        records: 需要添加的记录的具体内容组成的 JSON 数组，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    key_type: str
    records: Required[list[JSONObject]]


class AddRecordsResponse(StatusResponse):
    """添加记录的返回字段.

    Attributes:
        records: 由添加成功的记录的具体内容组成的 JSON 数组。
    """

    records: JSONValue = Field(
        None, description="由添加成功的记录的具体内容组成的 JSON 数组"
    )


class AddSheetBody(TypedDict, total=False):
    """添加子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        properties: 智能表属性。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    properties: JSONObject


class AddSheetResponse(StatusResponse):
    """添加子表的返回字段.

    Attributes:
        properties: 智能表属性。
    """

    properties: Optional[JSONObject] = Field(None, description="智能表属性")


class AddViewBody(TypedDict, total=False):
    """添加视图的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        view_title: 视图标题，必填。
        view_type: 视图类型。见，必填。
        property_gantt: 甘特视图属性,添加甘特图时必填。
        property_calendar: 日历视图属性，添加日历视图时必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_title: Required[str]
    view_type: Required[str]
    property_gantt: JSONObject
    property_calendar: JSONObject


class AddViewResponse(StatusResponse):
    """添加视图的返回字段.

    Attributes:
        view: 添加视图响应。
    """

    view: JSONValue = Field(None, description="添加视图响应")


class DeleteFieldGroupsBody(TypedDict, total=False):
    """删除编组的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 子表ID，必填。
        field_group_ids: 要删除的编组 ID，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_group_ids: Required[list[str]]


class DeleteFieldsBody(TypedDict, total=False):
    """删除字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 表格ID，必填。
        field_ids: 需要删除的字段id列表，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_ids: Required[list[str]]


class DeleteRecordsBody(TypedDict, total=False):
    """删除记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        record_ids: 要删除的记录 ID，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    record_ids: Required[list[str]]


class DeleteSheetBody(TypedDict, total=False):
    """删除子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 删除的Smartsheet 子表 ID，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]


class DeleteViewsBody(TypedDict, total=False):
    """删除视图的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        view_ids: 要删除的视图ID列表，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_ids: Required[list[str]]


class GetFieldGroupsBody(TypedDict, total=False):
    """获取编组的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 表格ID，必填。
        offset: 偏移量，初始值为 0。
        limit: 分页大小 , 每页返回多少条数据。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    offset: int
    limit: int


class GetFieldGroupsResponse(StatusResponse):
    """获取编组的返回字段.

    Attributes:
        total: 编组数量。
        has_more: 是否还有更多数据。
        next: 下一偏移位置。
        field_groups: 编组列表。
    """

    total: Optional[int] = Field(None, description="编组数量")
    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next: Optional[int] = Field(None, description="下一偏移位置")
    field_groups: Optional[list[JSONObject]] = Field(None, description="编组列表")


class GetFieldsBody(TypedDict, total=False):
    """查询字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 表格ID，必填。
        offset: 偏移量，初始值为 0。
        limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 个字段，当总数小于 1000 时，返回全部字段；limit 最大值为 1000。
        view_id: 视图 ID。
        field_ids: 由字段 ID 组成的 JSON 数组。
        field_titles: 由字段标题组成的 JSON 数组。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    offset: int
    limit: int
    view_id: str
    field_ids: list[str]
    field_titles: list[str]


class GetFieldsResponse(StatusResponse):
    """查询字段的返回字段.

    Attributes:
        total: 字段总数。
        fields: 字段详情。
    """

    total: JSONValue = Field(None, description="字段总数")
    fields: JSONValue = Field(None, description="字段详情")


class GetRecordsBody(TypedDict, total=False):
    """查询记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        view_id: 视图 ID。
        record_ids: 由记录 ID 组成的 JSON 数组。
        key_type: 返回记录中单元格的key类型。
        field_titles: 返回指定列，由字段标题组成的 JSON 数组 ，key_type 为 `CELL_VALUE_KEY_TYPE_FIELD_TITLE` 时有效。
        field_ids: 返回指定列，由字段 ID 组成的 JSON 数组 ，key_type 为 `CELL_VALUE_KEY_TYPE_FIELD_ID` 时有效。
        sort: 对返回记录进行排序。
        offset: 偏移量，初始值为 0。
        limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 行记录，当总数小于 1000 时，返回全部记录；limit 最大值为 1000。
        ver: 版本号。
        filter_spec: 过滤设置，不支持和sort一起使用。
        need_formula_result: 是否返回公式、引用的结果。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_id: str
    record_ids: list[str]
    key_type: str
    field_titles: list[str]
    field_ids: list[str]
    sort: list[JSONObject]
    offset: int
    limit: int
    ver: int
    filter_spec: JSONObject
    need_formula_result: bool


class GetRecordsResponse(StatusResponse):
    """查询记录的返回字段.

    Attributes:
        ver: 版本号。
    """

    ver: Optional[int] = Field(None, description="版本号")


class GetSheetBody(TypedDict, total=False):
    """查询子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 指定子表ID查询。
        need_all_type_sheet: 获取所有类型子表。为true时可获取包含仪表盘和说明页在内的所有类型的子表。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: str
    need_all_type_sheet: bool


class GetSheetResponse(StatusResponse):
    """查询子表的返回字段.

    Attributes:
        sheet_list: object[] 智能表信息。
    """

    sheet_list: JSONValue = Field(None, description="object\\[\\] 智能表信息")


class GetViewsBody(TypedDict, total=False):
    """查询视图的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        view_ids: 需要查询的视图 ID 数组。
        offset: 偏移量，初始值为 0。
        limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 个视图，当总数小于 1000 时，返回全部视图；limit 最大值为 1000。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_ids: list[str]
    offset: int
    limit: int


class GetViewsResponse(StatusResponse):
    """查询视图的返回字段.

    Attributes:
        total: 符合筛选条件的视图总数。
        has_more: 是否还有更多项。
        next: 下次下一个搜索结果的偏移量。
        views: 视图数据。
    """

    total: Optional[int] = Field(None, description="符合筛选条件的视图总数")
    has_more: Optional[bool] = Field(None, description="是否还有更多项")
    next: Optional[int] = Field(None, description="下次下一个搜索结果的偏移量")
    views: JSONValue = Field(None, description="视图数据")


class UpdateFieldGroupBody(TypedDict, total=False):
    """更新编组的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 表格ID，必填。
        field_group_id: 编组id，必填。
        name: 编组名称，不能和已有名称重复。
        children: 编组内容。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    field_group_id: Required[str]
    name: str
    children: list[JSONObject]


class UpdateFieldGroupResponse(StatusResponse):
    """更新编组的返回字段.

    Attributes:
        field_group: 智能表格字段分组。
    """

    field_group: JSONValue = Field(None, description="field_group")


class UpdateFieldsBody(TypedDict, total=False):
    """更新字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 表格ID，必填。
        fields: 字段详情，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    fields: Required[list[JSONObject]]


class UpdateFieldsResponse(StatusResponse):
    """更新字段的返回字段.

    Attributes:
        fields: 字段详情。
    """

    fields: JSONValue = Field(None, description="字段详情")


class UpdateRecordsBody(TypedDict, total=False):
    """更新记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        key_type: 返回记录中单元格的key类型。
        records: 由需要更新的记录组成的 JSON 数组，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    key_type: str
    records: Required[list[JSONObject]]


class UpdateRecordsResponse(StatusResponse):
    """更新记录的返回字段.

    Attributes:
        records: 由更新成功的记录的具体内容组成的 JSON 数组。
    """

    records: JSONValue = Field(
        None, description="由更新成功的记录的具体内容组成的 JSON 数组"
    )


class UpdateSheetBody(TypedDict, total=False):
    """更新子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        properties: 要更新的工作表属性。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    properties: JSONObject


class UpdateViewBody(TypedDict, total=False):
    """更新视图的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        view_id: 视图ID，必填。
        view_title: 视图标题。
        property: 视图的排序/过滤/分组/填色配置。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_id: Required[str]
    view_title: str
    property: JSONObject


class UpdateViewResponse(StatusResponse):
    """更新视图的返回字段.

    Attributes:
        view: 更新成功的视图内容。
    """

    view: JSONValue = Field(None, description="更新成功的视图内容")


class WebhookResponse(StatusResponse):
    """通过 Webhook 添加或更新智能表格记录的返回字段.

    Attributes:
        add_records: 由添加成功的记录的具体内容组成的 JSON 数组。
        update_records: 已更新的记录。
    """

    add_records: JSONValue = Field(
        None, description="由添加成功的记录的具体内容组成的 JSON 数组"
    )
    update_records: Optional[list[JSONObject]] = Field(None, description="已更新的记录")


class WebhookAddRecord(TypedDict):
    """Webhook Add Record 字段.

    Attributes:
        values: 按字段组织的记录值。
    """

    values: JSONObject


class WebhookUpdateRecord(WebhookAddRecord):
    """Webhook Update Record 字段.

    Attributes:
        record_id: 要更新的记录标识。
    """

    record_id: str


class WebhookBody(TypedDict, total=False):
    """Webhook Body 字段.

    Attributes:
        add_records: 需要添加的记录的具体内容组成的 JSON 数组。
        update_records: 本次批量更新的记录内容。
    """

    add_records: list[WebhookAddRecord]
    update_records: list[WebhookUpdateRecord]
