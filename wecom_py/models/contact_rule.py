"""企业微信 contact_rule 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, RequestFields
from ..core.models import StatusResponse as StatusResponse


class ContactScope(RequestFields, total=False):
    """通讯录可见范围.

    Attributes:
        userid: 成员 UserID 列表。
        partyid: 部门标识列表。
        tagid: 标签标识列表。
    """

    userid: list[str]
    partyid: list[int]
    tagid: list[int]


class ContactRule(RequestFields, total=False):
    """通讯录权限规则.

    Attributes:
        rule_type: 创建时指定的规则类型。
        rule_id: 更新的规则标识。
        range: 规则作用范围。
        whitelist: 例外人员和组织。
    """

    rule_type: int
    rule_id: int
    range: ContactScope
    whitelist: ContactScope


class CreateBody(TypedDict, total=False):
    """创建规则的 JSON 业务字段.

    Attributes:
        rules: 要创建的规则列表，最多支持 100 条，必填。
    """

    rules: Required[list[ContactRule]]


class CreateResponse(StatusResponse):
    """创建规则的返回字段.

    Attributes:
        rule_ids: 创建成功后生成的规则 ID 列表，与请求 `rules` 顺序对应。
    """

    rule_ids: Optional[list[StrictInt]] = Field(
        None, description="创建成功后生成的规则 ID 列表，与请求 `rules` 顺序对应"
    )


class DeleteBody(TypedDict, total=False):
    """删除规则的 JSON 业务字段.

    Attributes:
        rule_ids: 要删除的规则 ID 列表，最多支持 100 个，必填。
    """

    rule_ids: Required[Annotated[list[int], Field(max_length=100)]]


class ListResponse(StatusResponse):
    """读取规则列表的返回字段.

    Attributes:
        rules: 通讯录隐藏规则列表。
    """

    rules: Optional[list[JSONObject]] = Field(None, description="通讯录隐藏规则列表")


class UpdateBody(TypedDict, total=False):
    """修改规则的 JSON 业务字段.

    Attributes:
        rules: 要修改的规则列表，最多支持 100 条，必填。
    """

    rules: Required[list[ContactRule]]


class UpdateResponse(StatusResponse):
    """修改规则的返回字段.

    Attributes:
        rules: 要修改的规则列表，最多支持 100 条。
    """

    rules: Optional[list[JSONObject]] = Field(None, description="rules")
