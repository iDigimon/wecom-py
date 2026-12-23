"""企业微信 corp_group.rule 数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class AddRuleBody(TypedDict, total=False):
    """新增对接规则的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        rule_info: 上下游关系规则的详情，必填。
    """

    chain_id: Required[str]
    rule_info: Required[JSONObject]


class AddRuleResponse(StatusResponse):
    """新增对接规则的返回字段.

    Attributes:
        rule_id: 上下游规则id。
    """

    rule_id: JSONValue = Field(None, description="上下游规则id")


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

    rule_info: JSONValue = Field(None, description="上下游关系规则的详情")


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

    rule_ids: JSONValue = Field(None, description="上下游关系规则的id")


class ModifyRuleBody(TypedDict, total=False):
    """更新对接规则的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        rule_id: 上下游规则id，必填。
        rule_info: 上下游关系规则的详情，必填。
    """

    chain_id: Required[str]
    rule_id: Required[int]
    rule_info: Required[JSONObject]
