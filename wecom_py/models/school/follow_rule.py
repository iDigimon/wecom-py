"""家长添加老师的规则的数据模型."""

from typing import Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class AddFollowRuleBody(TypedDict, total=False):
    """添加规则配置的 JSON 业务字段.

    Attributes:
        external_subscriber_range: 适用规则的家长范围对象，按协议原名填写，必填。
        user_range: 允许家长添加好友的教师范围对象，按协议原名填写，必填。
    """

    external_subscriber_range: Required[JSONObject]
    user_range: Required[JSONObject]


class AddFollowRuleResponse(StatusResponse):
    """添加规则配置的返回字段.

    Attributes:
        rule_id: 添加的规则id。
    """

    rule_id: Optional[Union[StrictInt, str]] = Field(None, description="添加的规则id")


class DelFollowRuleBody(TypedDict, total=False):
    """删除规则配置的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，从1开始自增，必填。
    """

    rule_id: Required[int]


class EditFollowRuleBody(TypedDict, total=False):
    """编辑规则配置的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，从1开始自增，必填。
        external_subscriber_range: 适用规则的家长范围对象，按协议原名填写。
        user_range: 允许家长添加好友的教师范围对象，按协议原名填写。
    """

    rule_id: Required[int]
    external_subscriber_range: JSONObject
    user_range: JSONObject


class ListFollowRuleResponse(StatusResponse):
    """获取家长可添加老师的规则配置的返回字段.

    Attributes:
        follow_rule: 企业关注者（家长）可以添加企业成员（老师）好友的规则。
    """

    follow_rule: Optional[list[JSONObject]] = Field(
        None, description="企业关注者（家长）可以添加企业成员（老师）好友的规则"
    )
