"""客户联系敏感词规则的数据模型."""

from typing import Any, Literal, Mapping, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)
from .content import MemberScope


class InterceptCondition(RequestFields, total=False):
    """消息拦截附加条件.

    Attributes:
        semantics_list: 要匹配的语义类型。
    """

    semantics_list: list[int]


class AddInterceptRuleBody(TypedDict, total=False):
    """新建敏感词规则的 JSON 业务字段.

    Attributes:
        rule_name: 规则名称，长度1~20个utf8字符，必填。
        word_list: 敏感词列表，敏感词长度1~32个utf8字符，列表大小不能超过300个，必填。
        semantics_list: 额外的拦截语义规则，1：手机号、2：邮箱地址、3：红包。
        intercept_type: 拦截方式，1:警告并拦截发送；2:仅发警告，必填。
        applicable_range: 需要执行拦截规则的成员和部门，必填。
    """

    rule_name: Required[str]
    word_list: Required[list[str]]
    semantics_list: list[int]
    intercept_type: Required[IntOption[Literal[1, 2]]]
    applicable_range: Required[MemberScope]


class AddInterceptRuleResponse(StatusResponse):
    """新建敏感词规则的返回字段.

    Attributes:
        rule_id: 规则id。
    """

    rule_id: Optional[Union[StrictInt, str]] = Field(None, description="规则id")


class DelInterceptRuleBody(TypedDict, total=False):
    """删除敏感词规则的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，必填。
    """

    rule_id: Required[str]


class GetInterceptRuleBody(TypedDict, total=False):
    """获取敏感词规则详情的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，必填。
    """

    rule_id: Required[str]


class GetInterceptRuleListResponse(StatusResponse):
    """获取敏感词规则列表的返回字段.

    Attributes:
        rule_list: 聊天敏感词拦截规则列表。
    """

    rule_list: Optional[list[JSONObject]] = Field(None, description="rule_list")


class GetInterceptRuleResponse(StatusResponse):
    """获取敏感词规则详情的返回字段.

    Attributes:
        rule: 聊天敏感词拦截规则。
    """

    rule: Optional[JSONObject] = Field(None, description="rule")


class UpdateInterceptRuleBody(TypedDict, total=False):
    """修改敏感词规则的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，必填。
        rule_name: 规则名称，长度1~20个utf8字符。
        word_list: 敏感词列表，敏感词长度1~32个utf8字符，列表大小不能超过300个。
        extra_rule: 额外的规则。
        intercept_type: 拦截方式，1:警告并拦截发送；2:仅发警告。
        add_applicable_range: 需要新增的使用范围。
        remove_applicable_range: 需要删除的使用范围。
    """

    rule_id: Required[str]
    rule_name: str
    word_list: list[str]
    extra_rule: InterceptCondition
    intercept_type: IntOption[Literal[1, 2]]
    add_applicable_range: MemberScope
    remove_applicable_range: MemberScope


def _check_intercept_range(body: Mapping[str, Any]) -> None:
    """检查拦截规则是否包含成员或部门.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    scope = body["applicable_range"]
    if not scope.get("user_list") and not scope.get("department_list"):
        raise ValueError("Provide users or departments for applicable_range")
