"""企业微信 we_doc.smart_sheet.smart_sheet 数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, RequestFields, UInt32
from ....core.models import StatusResponse as StatusResponse


class GroupChild(RequestFields, total=False):
    """智能表格编组字段.

    Attributes:
        field_id: 字段标识。
    """

    field_id: str


class SheetField(RequestFields, total=False):
    """智能表格列定义.

    Attributes:
        field_id: 更新字段时传入的字段标识。
        field_title: 字段名称。
        field_type: 字段类型。
    """

    field_id: str
    field_title: str
    field_type: str


class SheetRecord(RequestFields, total=False):
    """智能表格记录.

    Attributes:
        record_id: 更新已有记录时必填。
        values: 必填。以字段标题或字段标识为键，值按列类型填写。
    """

    record_id: str
    values: Required[JSONObject]


class SheetProperties(RequestFields, total=False):
    """智能表格子表信息.

    Attributes:
        sheet_id: 更新时传入的子表标识。
        title: 子表名称。
        index: 插入子表的位置。
    """

    sheet_id: str
    title: str
    index: int


class DateFields(RequestFields, total=False):
    """甘特图或日历视图的日期范围.

    Attributes:
        start_date_field_id: 必填。起始日期列的标识。
        end_date_field_id: 必填。结束日期列的标识。
    """

    start_date_field_id: Required[str]
    end_date_field_id: Required[str]


class RecordSort(RequestFields, total=False):
    """查询记录的排序规则.

    Attributes:
        field_title: 必填。排序列标题。
        desc: 是否降序，默认升序。
    """

    field_title: Required[str]
    desc: bool


class StringFilter(RequestFields, total=False):
    """文本列的过滤条件值.

    Attributes:
        value: 用于匹配的字符串列表。
    """

    value: list[str]


class FilterCondition(RequestFields, total=False):
    """记录筛选条件.

    Attributes:
        field_id: 字段标识。
        field_type: 列类型。
        operator: 比较运算符。
        string_value: 文本比较值。
        date_time_value: 日期或时间比较值。
    """

    field_id: str
    field_type: str
    operator: str
    string_value: StringFilter
    date_time_value: JSONObject


class FilterSpec(RequestFields, total=False):
    """智能表格的记录筛选器.

    Attributes:
        conjunction: 所有条件同时满足或任意一项满足。
        conditions: 筛选条件列表。
    """

    conjunction: Literal["CONJUNCTION_AND", "CONJUNCTION_OR"]
    conditions: list[FilterCondition]


class ViewColumn(RequestFields, total=False):
    """参与视图排序或分组的列.

    Attributes:
        field_id: 必填。列标识。
        desc: 是否降序。
    """

    field_id: Required[str]
    desc: bool


class ViewSort(RequestFields, total=False):
    """视图排序.

    Attributes:
        sort_infos: 按优先级排列的列。
    """

    sort_infos: list[ViewColumn]


class ViewGroup(RequestFields, total=False):
    """视图分组.

    Attributes:
        groups: 分组列。
    """

    groups: list[ViewColumn]


class ViewOptions(RequestFields, total=False):
    """智能表格视图属性.

    Attributes:
        auto_sort: 记录变更时再次排序。
        sort_spec: 排序配置。
        group_spec: 分组配置。
        filter_spec: 过滤配置。
        is_field_stat_enabled: 是否启用数据统计。
        field_visibility: 字段标识到显示状态的映射。
        frozen_field_count: 从首列开始冻结的列数。
        color_config: 填色规则。
    """

    auto_sort: bool
    sort_spec: ViewSort
    group_spec: ViewGroup
    filter_spec: FilterSpec
    is_field_stat_enabled: bool
    field_visibility: dict[str, bool]
    frozen_field_count: int
    color_config: JSONObject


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
    children: list[GroupChild]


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
    fields: Required[list[SheetField]]


class AddFieldsResponse(StatusResponse):
    """添加字段的返回字段.

    Attributes:
        fields: 字段详情。
    """

    fields: Optional[list[JSONObject]] = Field(None, description="字段详情")


class AddRecordsBody(TypedDict, total=False):
    """添加记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。
        records: 待添加的行，例如 [{"values": {"数量": 1}}]，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    key_type: Literal["CELL_VALUE_KEY_TYPE_FIELD_TITLE", "CELL_VALUE_KEY_TYPE_FIELD_ID"]
    records: Required[list[SheetRecord]]


class AddRecordsResponse(StatusResponse):
    """添加记录的返回字段.

    Attributes:
        records: 由添加成功的记录的具体内容组成的 JSON 数组。
    """

    records: Optional[list[JSONObject]] = Field(
        None, description="由添加成功的记录的具体内容组成的 JSON 数组"
    )


class AddSheetBody(TypedDict, total=False):
    """添加子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        properties: 智能表属性。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    properties: SheetProperties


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
        view_type: 视图类型，可选表格、看板、画册、甘特图或日历。甘特图和日历需提供对应属性，必填。
        property_gantt: 甘特视图属性,添加甘特图时必填。
        property_calendar: 日历视图属性，添加日历视图时必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    view_title: Required[str]
    view_type: Required[
        Literal[
            "VIEW_TYPE_GRID",
            "VIEW_TYPE_KANBAN",
            "VIEW_TYPE_GALLERY",
            "VIEW_TYPE_GANTT",
            "VIEW_TYPE_CALENDAR",
        ]
    ]
    property_gantt: DateFields
    property_calendar: DateFields


class AddViewResponse(StatusResponse):
    """添加视图的返回字段.

    Attributes:
        view: 添加视图响应。
    """

    view: Optional[JSONObject] = Field(None, description="添加视图响应")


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
    offset: UInt32
    limit: UInt32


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
    limit: Annotated[int, Field(le=1000)]
    view_id: str
    field_ids: list[str]
    field_titles: list[str]


class GetFieldsResponse(StatusResponse):
    """查询字段的返回字段.

    Attributes:
        total: 字段总数。
        fields: 字段详情。
    """

    total: Optional[StrictInt] = Field(None, description="字段总数")
    fields: Optional[list[JSONObject]] = Field(None, description="字段详情")


class GetRecordsBody(TypedDict, total=False):
    """查询记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        view_id: 视图 ID。
        record_ids: 由记录 ID 组成的 JSON 数组。
        key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。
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
    key_type: Literal["CELL_VALUE_KEY_TYPE_FIELD_TITLE", "CELL_VALUE_KEY_TYPE_FIELD_ID"]
    field_titles: list[str]
    field_ids: list[str]
    sort: list[RecordSort]
    offset: UInt32
    limit: Annotated[int, Field(ge=0, le=1000)]
    ver: UInt32
    filter_spec: FilterSpec
    need_formula_result: bool


class GetRecordsResponse(StatusResponse):
    """查询记录的返回字段.

    Attributes:
        ver: 版本号。
        total: 符合筛选条件的记录总数。
        has_more: 是否还有下一页。
        next: 下一次查询的偏移量。
        records: 本页记录列表。
    """

    ver: Optional[int] = Field(None, description="版本号")
    total: Optional[int] = Field(None, description="符合筛选条件的记录总数")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next: Optional[int] = Field(None, description="下一次查询的偏移量")
    records: Optional[list[JSONObject]] = Field(None, description="本页记录列表")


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

    sheet_list: Optional[list[JSONObject]] = Field(
        None, description="object\\[\\] 智能表信息"
    )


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
    offset: UInt32
    limit: Annotated[int, Field(ge=0, le=1000)]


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
    views: Optional[list[JSONObject]] = Field(None, description="视图数据")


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
    children: list[GroupChild]


class UpdateFieldGroupResponse(StatusResponse):
    """更新编组的返回字段.

    Attributes:
        field_group: 智能表格字段分组。
    """

    field_group: Optional[JSONObject] = Field(None, description="field_group")


class UpdateFieldsBody(TypedDict, total=False):
    """更新字段的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: 表格ID，必填。
        fields: 字段详情，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    fields: Required[list[SheetField]]


class UpdateFieldsResponse(StatusResponse):
    """更新字段的返回字段.

    Attributes:
        fields: 字段详情。
    """

    fields: Optional[list[JSONObject]] = Field(None, description="字段详情")


class UpdateRecordsBody(TypedDict, total=False):
    """更新记录的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        sheet_id: Smartsheet 子表ID，必填。
        key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。
        records: 要修改的行，例如 [{"record_id": "row", "values": {"数量": 2}}]，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    sheet_id: Required[str]
    key_type: Literal["CELL_VALUE_KEY_TYPE_FIELD_TITLE", "CELL_VALUE_KEY_TYPE_FIELD_ID"]
    records: Required[list[SheetRecord]]


class UpdateRecordsResponse(StatusResponse):
    """更新记录的返回字段.

    Attributes:
        records: 由更新成功的记录的具体内容组成的 JSON 数组。
    """

    records: Optional[list[JSONObject]] = Field(
        None, description="由更新成功的记录的具体内容组成的 JSON 数组"
    )


class UpdateSheetBody(TypedDict, total=False):
    """更新子表的 JSON 业务字段.

    Attributes:
        doc_id: 文档的docid，协议字段 docid，必填。
        properties: 要更新的工作表属性。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    properties: SheetProperties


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
    property: ViewOptions


class UpdateViewResponse(StatusResponse):
    """更新视图的返回字段.

    Attributes:
        view: 更新成功的视图内容。
    """

    view: Optional[JSONObject] = Field(None, description="更新成功的视图内容")


class WebhookResponse(StatusResponse):
    """通过 Webhook 添加或更新智能表格记录的返回字段.

    Attributes:
        add_records: 由添加成功的记录的具体内容组成的 JSON 数组。
        update_records: 已更新的记录。
    """

    add_records: Optional[list[JSONObject]] = Field(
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
        add_records: 新增记录，与 update_records 至少提供一项。
        update_records: 更新记录，与 add_records 至少提供一项。
    """

    add_records: list[WebhookAddRecord]
    update_records: list[WebhookUpdateRecord]


def _check_view_properties(body: Mapping[str, Any]) -> None:
    """检查甘特图或日历视图的特有配置.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    if body["view_type"] == "VIEW_TYPE_GANTT" and not body.get("property_gantt"):
        raise ValueError("Gantt views require property_gantt")
    if body["view_type"] == "VIEW_TYPE_CALENDAR" and not body.get("property_calendar"):
        raise ValueError("Calendar views require property_calendar")


def _check_record_filter(body: Mapping[str, Any]) -> None:
    """检查排序和筛选参数是否互斥.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    if "sort" in body and "filter_spec" in body:
        raise ValueError("sort and filter_spec are mutually exclusive")
