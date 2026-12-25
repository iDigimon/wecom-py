"""企业微信 we_doc.smart_sheet.content_priv 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import IntOption, JSONObject, JSONValue, RequestFields, UInt32
from ....core.models import StatusResponse as StatusResponse


class RuleMembers(RequestFields, total=False):
    """智能表格规则成员.

    Attributes:
        userid_list: 成员 UserID 列表。
    """

    userid_list: list[str]


class FieldRule(RequestFields, total=False):
    """单列权限.

    Attributes:
        field_id: 列标识。
        can_edit: 允许修改。
        can_insert: 允许插入。
        can_view: 允许查看。
    """

    field_id: str
    can_edit: bool
    can_insert: bool
    can_view: bool


class FieldPrivileges(RequestFields, total=False):
    """字段权限设置.

    Attributes:
        field_range_type: 字段范围。
        field_rule_list: 每列权限。
    """

    field_range_type: int
    field_rule_list: list[FieldRule]


class RecordRule(RequestFields, total=False):
    """记录权限条件.

    Attributes:
        field_id: 列标识。
        field_type: 列类型。
        oper_type: 比较操作。
        value: 随列类型变化的条件值。
    """

    field_id: str
    field_type: str
    oper_type: int
    value: list[JSONValue]


class RecordPrivileges(RequestFields, total=False):
    """记录权限设置.

    Attributes:
        record_range_type: 数据范围。
        record_rule_list: 记录筛选条件。
    """

    record_range_type: int
    record_rule_list: list[RecordRule]


class SheetPrivileges(RequestFields, total=False):
    """子表权限.

    Attributes:
        sheet_id: 子表标识。
        priv: 权限级别。
        can_insert_record: 允许新增记录。
        can_delete_record: 允许删除记录。
        can_create_modify_delete_view: 允许管理视图。
        field_priv: 字段权限。
        record_priv: 记录权限。
        clear: 清空覆盖设置。
    """

    sheet_id: str
    priv: int
    can_insert_record: bool
    can_delete_record: bool
    can_create_modify_delete_view: bool
    field_priv: FieldPrivileges
    record_priv: RecordPrivileges
    clear: bool


class CreateRuleBody(TypedDict, total=False):
    """新增智能表格指定成员额外权限的 JSON 业务字段.

    Attributes:
        doc_id: 智能表ID，通过创建后获得，协议字段 docid，必填。
        name: 更新权限名称，仅当type为2时有效，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    name: Required[str]


class CreateRuleResponse(StatusResponse):
    """新增智能表格指定成员额外权限的返回字段.

    Attributes:
        rule_id: 成员权限规则id。
    """

    rule_id: Optional[int] = Field(None, description="成员权限规则id")


class DeleteRuleBody(TypedDict, total=False):
    """删除智能表格指定成员额外权限的 JSON 业务字段.

    Attributes:
        doc_id: 智能表ID，通过创建后获得，协议字段 docid，必填。
        rule_id_list: 需要查询的规则id列表，查询额外权限时填写，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    rule_id_list: Required[list[int]]


class GetSheetPrivBody(TypedDict, total=False):
    """查询智能表格子表权限的 JSON 业务字段.

    Attributes:
        doc_id: 智能表ID，通过创建后获得，协议字段 docid，必填。
        type: 权限规则类型，1-全员权限，2-额外权限，必填。
        rule_id_list: 需要查询的规则id列表，查询额外权限时填写。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    type: Required[IntOption[Literal[1, 2]]]
    rule_id_list: list[int]


class GetSheetPrivResponse(StatusResponse):
    """查询智能表格子表权限的返回字段.

    Attributes:
        rule_list: 权限列表。
    """

    rule_list: Optional[list[JSONObject]] = Field(None, description="权限列表")


class ModRuleMemberBody(TypedDict, total=False):
    """更新智能表格指定成员额外权限的 JSON 业务字段.

    Attributes:
        doc_id: 智能表ID，通过创建后获得，协议字段 docid，必填。
        rule_id: 当type为2时必填，必填。
        add_member_range: 新增成员。
        del_member_range: 删除成员。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    rule_id: Required[UInt32]
    add_member_range: RuleMembers
    del_member_range: RuleMembers


class UpdateSheetPrivBody(TypedDict, total=False):
    """更新智能表格子表权限的 JSON 业务字段.

    Attributes:
        doc_id: 智能表ID，通过创建后获得，协议字段 docid，必填。
        type: 权限规则类型，1-全员权限，2-额外权限，必填。
        rule_id: 当type为2时必填。
        name: 更新权限名称，仅当type为2时有效。
        priv_list: 针对不同子表设置内容权限。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    type: Required[IntOption[Literal[1, 2]]]
    rule_id: UInt32
    name: str
    priv_list: list[SheetPrivileges]
