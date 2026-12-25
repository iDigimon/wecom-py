"""文档内容、成员与权限的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
    UInt32,
)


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
    document: Optional[JSONObject] = Field(None, description="文档内容根节点，详见Node")


class DocumentMember(RequestFields, total=False):
    """协作者身份和文档权限.

    Attributes:
        type: 成员类型。
        userid: 成员 UserID。
        departmentid: 部门标识。
        tmp_external_userid: 临时外部成员标识。
        auth: 权限级别。
    """

    type: int
    userid: str
    departmentid: int
    tmp_external_userid: str
    auth: int


class DocumentWatermark(RequestFields, total=False):
    """文档水印.

    Attributes:
        margin_type: 水印间距类型。
        show_visitor_name: 是否展示访问者名称。
        show_text: 是否展示自定义文案。
        text: 自定义水印文字。
    """

    margin_type: int
    show_visitor_name: bool
    show_text: bool
    text: str


class CreateDocBody(TypedDict, total=False):
    """新建文档的 JSON 业务字段.

    Attributes:
        space_id: 空间spaceid。若指定`spaceid`，则`fatherid`也要同时指定，协议字段 spaceid。
        father_id: 父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。
        doc_type: 文档类型, 3:文档 4:表格 10:智能表格 11:智能文档，必填。
        doc_name: 文档名字（注意：文件名最多填255个字符, 超过255个字符会被截断），必填。
        admin_users: 文档管理员userid。
    """

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    doc_type: Required[IntOption[Literal[3, 4, 10, 11]]]
    doc_name: Required[str]
    admin_users: list[str]


class CreateDocResponse(StatusResponse):
    """新建文档的返回字段.

    Attributes:
        url: 新建文档的访问链接。
        doc_id: 新建文档的docid，协议字段 docid。
    """

    url: Optional[str] = Field(None, description="新建文档的访问链接")
    doc_id: Optional[str] = Field(None, alias="docid", description="新建文档的docid")


class DelDocBody(TypedDict, total=False):
    """删除文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID，与 form_id 二选一，仅限本应用创建，协议字段 docid。
        form_id: 收集表 ID，与 doc_id 二选一，仅限本应用创建，协议字段 formid。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]


class DocGetAuthBody(TypedDict, total=False):
    """获取文档权限信息的 JSON 业务字段.

    Attributes:
        doc_id: 文档id，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class DocGetAuthResponse(StatusResponse):
    """获取文档权限信息的返回字段.

    Attributes:
        access_rule: 文档的查看规则。
        secure_setting: 文档安全设置。
        doc_member_list: 文档通知范围及权限列表。
        co_auth_list: 文档查看权限特定部门列表，可以直接浏览文档。
    """

    access_rule: Optional[JSONObject] = Field(None, description="文档的查看规则")
    secure_setting: Optional[JSONObject] = Field(None, description="secure_setting")
    doc_member_list: Optional[list[JSONObject]] = Field(
        None, description="文档通知范围及权限列表"
    )
    co_auth_list: Optional[list[JSONObject]] = Field(
        None, description="文档查看权限特定部门列表，可以直接浏览文档"
    )


class DocShareBody(TypedDict, total=False):
    """分享文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID，与 form_id 二选一，协议字段 docid。
        form_id: 收集表 ID，与 doc_id 二选一，协议字段 formid。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]


class DocShareResponse(StatusResponse):
    """分享文档的返回字段.

    Attributes:
        share_url: 文档分享链接。
    """

    share_url: Optional[str] = Field(None, description="文档分享链接")


class GetDocBaseInfoBody(TypedDict, total=False):
    """获取文档基础信息的 JSON 业务字段.

    Attributes:
        doc_id: 文档docid，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetDocBaseInfoResponse(StatusResponse):
    """获取文档基础信息的返回字段.

    Attributes:
        doc_base_info: 文档基础信息。
    """

    doc_base_info: Optional[JSONObject] = Field(None, description="doc_base_info")


class ModDocJoinRuleBody(TypedDict, total=False):
    """修改文档加入规则的 JSON 业务字段.

    Attributes:
        doc_id: 操作的docid，协议字段 docid，必填。
        enable_corp_internal: 是否允许企业内成员浏览文档, 有值则覆盖。
        corp_internal_auth: 企业内成员主动查看文档后获得的权限类型 1:只读 2:读写, 有值则覆盖。
        enable_corp_external: 是否允许企业外成员浏览文档, 有值则覆盖。
        corp_external_auth: 企业外成员查看文档后获得的权限，1 只读，2 读写。
        corp_internal_approve_only_by_admin: 企业内成员加入文档是否必须由管理员审批，enable_corp_internal为false时，只能为true，有值则覆盖。设置为true之前，文档需要有至少一个管理员。
        corp_external_approve_only_by_admin: 是否仅允许管理员审批企业外部的加入申请。
        ban_share_external: 是否禁止文档分享到企业外, 有值则覆盖。
        update_co_auth_list: 是否更新文档查看权限的特定部门, true时更新特定部门列表。
        co_auth_list: 需要更新文档查看权限特定部门时, 覆盖之前部门, 特别的: 列表为空则清空。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    enable_corp_internal: bool
    corp_internal_auth: IntOption[Literal[1, 2]]
    enable_corp_external: bool
    corp_external_auth: IntOption[Literal[1, 2]]
    corp_internal_approve_only_by_admin: bool
    corp_external_approve_only_by_admin: bool
    ban_share_external: bool
    update_co_auth_list: bool
    co_auth_list: list[DocumentMember]


class ModDocMemberBody(TypedDict, total=False):
    """修改文档成员与权限的 JSON 业务字段.

    Attributes:
        doc_id: 操作的文档id，协议字段 docid，必填。
        update_file_member_list: 更新文档成员的列表, 批次大小最大100。
        del_file_member_list: 删除的文档成员列表，批次大小最大一百。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    update_file_member_list: list[DocumentMember]
    del_file_member_list: list[DocumentMember]


class ModDocSaftySettingBody(TypedDict, total=False):
    """修改文档安全设置的 JSON 业务字段.

    Attributes:
        doc_id: 操作的文档id，协议字段 docid，必填。
        enable_read_only_copy: 是否允许只读成员复制、下载文档，有值则覆盖，协议字段 enable_readonly_copy。
        watermark: 水印设置。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    enable_read_only_copy: Annotated[bool, Field(alias="enable_readonly_copy")]
    watermark: DocumentWatermark


class RenameDocBody(TypedDict, total=False):
    """重命名文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档 ID，与 form_id 二选一，仅限本应用创建，协议字段 docid。
        form_id: 收集表 ID，与 doc_id 二选一，仅限本应用创建，协议字段 formid。
        new_name: 重命名后的文档名 （注意：文档名最多填255个字符, 英文算1个, 汉字算2个, 超过255个字符会被截断），必填。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]
    new_name: Required[str]
