"""企业微信 corp_group.rule 数据模型."""

from typing import Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class OwnerRange(RequestFields, total=False):
    """上游企业可见范围.

    Attributes:
        departmentids: 部门标识列表。
        userids: 成员标识列表。
    """

    departmentids: list[str]
    userids: list[str]


class MemberRange(RequestFields, total=False):
    """下游企业可见范围.

    Attributes:
        groupids: 企业分组标识列表。
        corpids: 企业标识列表。
    """

    groupids: list[str]
    corpids: list[str]


class ChainRule(RequestFields, total=False):
    """上下游可见性规则.

    Attributes:
        owner_corp_range: 上游组织与成员。
        member_corp_range: 下游分组与企业。
    """

    owner_corp_range: OwnerRange
    member_corp_range: MemberRange


class AddRuleBody(TypedDict, total=False):
    """新增对接规则的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        rule_info: 上下游关系规则的详情，必填。
    """

    chain_id: Required[str]
    rule_info: Required[ChainRule]


class AddRuleResponse(StatusResponse):
    """新增对接规则的返回字段.

    Attributes:
        rule_id: 上下游规则id。
    """

    rule_id: Optional[Union[StrictInt, str]] = Field(None, description="上下游规则id")


class DeleteRuleBody(TypedDict, total=False):
    """删除对接规则的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        rule_id: 上下游规则id，必填。
    """

    chain_id: Required[str]
    rule_id: Required[int]


class GetRuleInfoBody(TypedDict, total=False):
    """获取对接规则详情的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        rule_id: 上下游规则id，必填。
    """

    chain_id: Required[str]
    rule_id: Required[int]


class GetRuleInfoResponse(StatusResponse):
    """获取对接规则详情的返回字段.

    Attributes:
        rule_info: 上下游关系规则的详情。
    """

    rule_info: Optional[JSONObject] = Field(None, description="上下游关系规则的详情")


class ListIdsBody(TypedDict, total=False):
    """获取对接规则id列表的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
    """

    chain_id: Required[str]


class ListIdsResponse(StatusResponse):
    """获取对接规则id列表的返回字段.

    Attributes:
        rule_ids: 上下游关系规则的id。
    """

    rule_ids: Optional[list[StrictInt]] = Field(None, description="上下游关系规则的id")


class ModifyRuleBody(TypedDict, total=False):
    """更新对接规则的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        rule_id: 上下游规则id，必填。
        rule_info: 上下游关系规则的详情，必填。
    """

    chain_id: Required[str]
    rule_id: Required[int]
    rule_info: Required[ChainRule]
