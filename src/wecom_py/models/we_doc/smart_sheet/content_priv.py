"""企业微信 we_doc.smart_sheet.content_priv 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue
from ....core.models import StatusResponse as StatusResponse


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
    type: Required[int]
    rule_id_list: list[int]


class GetSheetPrivResponse(StatusResponse):
    """查询智能表格子表权限的返回字段.

    Attributes:
        rule_list: 权限列表。
    """

    rule_list: JSONValue = Field(None, description="权限列表")


class ModRuleMemberBody(TypedDict, total=False):
    """更新智能表格指定成员额外权限的 JSON 业务字段.

    Attributes:
        doc_id: 智能表ID，通过创建后获得，协议字段 docid，必填。
        rule_id: 当type为2时必填，必填。
        add_member_range: 新增成员。
        del_member_range: 删除成员。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    rule_id: Required[int]
    add_member_range: JSONObject
    del_member_range: JSONObject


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
    type: Required[int]
    rule_id: int
    name: str
    priv_list: list[JSONObject]
