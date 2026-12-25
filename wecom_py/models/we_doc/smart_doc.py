"""企业微信 we_doc.smart_doc 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class TextProperties(RequestFields, total=False):
    """文本块设置.

    Attributes:
        align: 对齐方式。
        text_align: 文字对齐方式。
        block_color: 块颜色。
    """

    align: int
    text_align: int
    block_color: str


class ImageProperties(RequestFields, total=False):
    """图片块设置.

    Attributes:
        url: 图片地址。
        width: 缩放后的宽度。
        height: 缩放后的高度。
        stroke: 是否描边。
    """

    url: str
    width: float
    height: float
    stroke: bool


class LinkProperties(RequestFields, total=False):
    """链接块设置.

    Attributes:
        link_url: 跳转地址。
        link_name: 链接名称。
        link_description: 链接描述。
    """

    link_url: str
    link_name: str
    link_description: str


class TodoProperties(RequestFields, total=False):
    """待办块设置.

    Attributes:
        checked: 是否已完成。
    """

    checked: bool


class ViewProperties(RequestFields, total=False):
    """数据表块设置.

    Attributes:
        doc_id: 智能表格文档标识。
        table_id: 关联的数据表标识。
        view_id: 视图标识。
        table_block_id: 表格块标识。
        enable_table_title: 展示表格标题。
        enable_add_row: 允许新增行。
    """

    doc_id: str
    table_id: str
    view_id: str
    table_block_id: str
    enable_table_title: bool
    enable_add_row: bool


class BlockProperties(RequestFields, total=False):
    """按文档块类型选择的展示属性.

    Attributes:
        text_props: 文本样式。
        image_props: 图片属性。
        link_props: 链接属性。
        todo_props: 待办状态。
        view_props: 智能表格视图。
        file_props: 文件属性。
        table_props: 表格属性。
        code_props: 代码块属性。
        column_props: 分栏配置。
        highlight_props: 背景块配置。
    """

    text_props: TextProperties
    image_props: ImageProperties
    link_props: LinkProperties
    todo_props: TodoProperties
    view_props: ViewProperties
    file_props: JSONObject
    table_props: JSONObject
    code_props: JSONObject
    column_props: JSONObject
    highlight_props: JSONObject


class DocumentBlock(RequestFields, total=False):
    """智能文档内容块.

    Attributes:
        id: 更新时使用的块标识。
        type: 内容块类型。
        title: 标题。
        content: 正文。
        parent_id: 父块标识。
        after_id: 排在当前块之前的块标识。
        props: 内容块属性。
    """

    id: str
    type: str
    title: str
    content: str
    parent_id: str
    after_id: str
    props: BlockProperties


class PageInfo(RequestFields, total=False):
    """智能文档页面信息.

    Attributes:
        page_id: 更新页面时使用的页面标识。
        title: 页面标题。
        parent_id: 父页面标识。
        after_id: 插入位置的前一页面标识。
        layout_mode: 布局方式。
    """

    page_id: str
    title: str
    parent_id: str
    after_id: str
    layout_mode: int


class EmbeddedSheet(RequestFields, total=False):
    """智能文档内的数据表.

    Attributes:
        block_id: 更新时使用的数据表块标识。
        title: 数据表名称。
        after_id: 前一个块的标识。
    """

    block_id: str
    title: str
    after_id: str


class PublishMember(RequestFields, total=False):
    """发布页面的可见对象.

    Attributes:
        type: 必填。1 企业成员，2 部门。
        userid: 成员类型为 1 时必填。
        departmentid: 成员类型为 2 时必填。
    """

    type: Required[IntOption[Literal[1, 2]]]
    userid: str
    departmentid: int


class AddBlocksBody(TypedDict, total=False):
    """添加内容块的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，可通过 接口创建，协议字段 docid，必填。
        page_id: 页面的id，必填。
        blocks: 需要添加的 Block 列表，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]
    blocks: Required[list[DocumentBlock]]


class AddBlocksResponse(StatusResponse):
    """添加内容块的返回字段.

    Attributes:
        blocks: 添加成功后返回的 Block 列表（含生成的 ID）。
    """

    blocks: Optional[list[JSONObject]] = Field(
        None, description="添加成功后返回的 Block 列表（含生成的 ID）"
    )


class AddPageBody(TypedDict, total=False):
    """添加页面的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，可通过 接口创建，协议字段 docid，必填。
        info: 需要添加的页面信息，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    info: Required[PageInfo]


class AddPageResponse(StatusResponse):
    """添加页面的返回字段.

    Attributes:
        info: 添加成功后返回的页面信息（含生成的 page_id）。
    """

    info: Optional[JSONObject] = Field(
        None, description="添加成功后返回的页面信息（含生成的 page_id）"
    )


class AddSmartSheetBody(TypedDict, total=False):
    """添加数据表的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        info: 数据表信息，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    info: Required[EmbeddedSheet]


class AddSmartSheetResponse(StatusResponse):
    """添加数据表的返回字段.

    Attributes:
        info: 添加成功后返回的数据表信息。
    """

    info: Optional[JSONObject] = Field(None, description="添加成功后返回的数据表信息")


class CancelPublishBody(TypedDict, total=False):
    """取消发布智能文档的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class DeleteBlocksBody(TypedDict, total=False):
    """删除内容块的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        page_id: 页面的id，必填。
        ids: 需要删除的 Block ID 列表，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]
    ids: Required[list[str]]


class DeletePageBody(TypedDict, total=False):
    """删除页面的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        page_id: 要删除的页面 ID，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]


class DeleteSmartSheetBody(TypedDict, total=False):
    """删除数据表的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        block_id: 要删除的数据表 Block ID，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    block_id: Required[str]


class ExportTaskBody(TypedDict, total=False):
    """提交导出任务的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        content_type: 期望返回的内容格式类型：`1`-Markdown 格式（目前仅支持此格式），必填。
        url: 目标资源地址。
        page_id: 指定要导出的 Page ID。若提供，则仅导出该 Page 及其所有子 Block 的内容；若不提供，则导出整个文档。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    content_type: Required[IntOption[Literal[1]]]
    url: str
    page_id: str


class ExportTaskResponse(StatusResponse):
    """提交导出任务的返回字段.

    Attributes:
        task_id: 异步任务 ID，用于调用 查询任务结果 接口轮询任务状态与结果。
    """

    task_id: Optional[str] = Field(
        None, description="异步任务 ID，用于调用 查询任务结果 接口轮询任务状态与结果"
    )


class GetBlockListBody(TypedDict, total=False):
    """获取内容块列表的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        page_id: 页面的 id，必填。
        ids: 需要获取的 Block ID 列表。
        start: 分批起始点，最小为0。
        limit: 分批大小，最大为200，默认为200。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]
    ids: list[str]
    start: int
    limit: Annotated[int, Field(le=200)]


class GetBlockListResponse(StatusResponse):
    """获取内容块列表的返回字段.

    Attributes:
        blocks: 返回的 Block 列表。
        has_more: true表示还有更多，false表示没有。
        next_start: 下一批的起始点。
    """

    blocks: Optional[list[JSONObject]] = Field(None, description="返回的 Block 列表")
    has_more: Optional[str] = Field(None, description="true表示还有更多，false表示没有")
    next_start: Optional[int] = Field(None, description="下一批的起始点")


class GetExportResultBody(TypedDict, total=False):
    """查询任务结果的 JSON 业务字段.

    Attributes:
        task_id: 异步任务 ID，用于调用 接口轮询任务状态与结果，必填。
    """

    task_id: Required[str]


class GetExportResultResponse(StatusResponse):
    """查询任务结果的返回字段.

    Attributes:
        task_done: 任务是否已完成：`true` - 已完成，`content` 字段有效。
        content: 任务完成时返回的内容。
    """

    task_done: Optional[bool] = Field(
        None, description="任务是否已完成：`true` - 已完成，`content` 字段有效"
    )
    content: Optional[str] = Field(None, description="任务完成时返回的内容")


class GetPageHierarchyBody(TypedDict, total=False):
    """获取页面结构的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，可通过 接口创建，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetPageHierarchyResponse(StatusResponse):
    """获取页面结构的返回字段.

    Attributes:
        pages: 页面层级列表。
    """

    pages: Optional[list[JSONObject]] = Field(None, description="页面层级列表")


class GetSmartSheetInfoBody(TypedDict, total=False):
    """获取数据源的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，可通过 接口创建，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetSmartSheetInfoResponse(StatusResponse):
    """获取数据源的返回字段.

    Attributes:
        ss_doc_id: 绑定的数据表docid，协议字段 ss_docid。
    """

    ss_doc_id: Optional[str] = Field(
        None, alias="ss_docid", description="绑定的数据表docid"
    )


class PublishBody(TypedDict, total=False):
    """发布智能文档的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，可通过 接口创建，协议字段 docid，必填。
        publish_range: 发布可见范围。1：企业内可见；3：企业内外可见；4：指定成员可见。不传时默认为1（企业内可见）。
        auth_list: 指定可见成员列表，`publish_range`为4时必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    publish_range: IntOption[Literal[1, 3, 4]]
    auth_list: list[PublishMember]


class PublishResponse(StatusResponse):
    """发布智能文档的返回字段.

    Attributes:
        share_code: 分享码。
        publish_url: 发布页访问链接，格式为 `。
        version: 发布版本号。
        publish_time: 发布时间戳（秒）。
        publish_doc_title: 发布页标题。
    """

    share_code: Optional[str] = Field(None, description="分享码")
    publish_url: Optional[str] = Field(None, description="发布页访问链接，格式为 `")
    version: Optional[int] = Field(None, description="发布版本号")
    publish_time: Optional[int] = Field(None, description="发布时间戳（秒）")
    publish_doc_title: Optional[str] = Field(None, description="发布页标题")


class PublishSettingBody(TypedDict, total=False):
    """修改发布页可查看范围的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        publish_range: 发布可见范围。1：企业内可见；3：企业内外可见；4：指定成员可见。
        auth_list: 指定可见成员列表，`publish_range`为4时必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    publish_range: IntOption[Literal[1, 3, 4]]
    auth_list: list[PublishMember]


class UpdateBlocksBody(TypedDict, total=False):
    """更新内容块的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        page_id: 页面的id，必填。
        blocks: 需要更新的 Block 列表，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    page_id: Required[str]
    blocks: Required[list[DocumentBlock]]


class UpdateBlocksResponse(StatusResponse):
    """更新内容块的返回字段.

    Attributes:
        blocks: 更新成功后返回的 Block 列表。
    """

    blocks: Optional[list[JSONObject]] = Field(
        None, description="更新成功后返回的 Block 列表"
    )


class UpdatePageBody(TypedDict, total=False):
    """更新页面的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        info: 需要更新的页面信息，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    info: Required[PageInfo]


class UpdatePageResponse(StatusResponse):
    """更新页面的返回字段.

    Attributes:
        info: 更新后的页面信息。
    """

    info: Optional[JSONObject] = Field(None, description="更新后的页面信息")


class UpdateSmartSheetBody(TypedDict, total=False):
    """更新数据表的 JSON 业务字段.

    Attributes:
        doc_id: 智能文档的文档 id，协议字段 docid，必填。
        info: 数据表信息，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    info: Required[EmbeddedSheet]


class UpdateSmartSheetResponse(StatusResponse):
    """更新数据表的返回字段.

    Attributes:
        info: 更新成功后返回的数据表信息。
    """

    info: Optional[JSONObject] = Field(None, description="更新成功后返回的数据表信息")
