"""企业微信 contact_rule 数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, JSONValue
from ..core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建规则的 JSON 业务字段.

    Attributes:
        rules: 要创建的规则列表，最多支持 100 条，必填。
    """

    rules: Required[list[JSONObject]]


class CreateResponse(StatusResponse):
    """创建规则的返回字段.

    Attributes:
        rule_ids: 创建成功后生成的规则 ID 列表，与请求 `rules` 顺序对应。
    """

    rule_ids: JSONValue = Field(
        None, description="创建成功后生成的规则 ID 列表，与请求 `rules` 顺序对应"
    )


class DeleteBody(TypedDict, total=False):
    """删除规则的 JSON 业务字段.

    Attributes:
        rule_ids: 要删除的规则 ID 列表，最多支持 100 个，必填。
    """

    rule_ids: Required[list[int]]


class ListResponse(StatusResponse):
    """读取规则列表的返回字段.

    Attributes:
        rules: 通讯录隐藏规则列表。
    """

    rules: JSONValue = Field(None, description="通讯录隐藏规则列表")


class UpdateBody(TypedDict, total=False):
    """修改规则的 JSON 业务字段.

    Attributes:
        rules: 要修改的规则列表，最多支持 100 条，必填。
    """

    rules: Required[list[JSONObject]]


class UpdateResponse(StatusResponse):
    """修改规则的返回字段.

    Attributes:
        rules: 要修改的规则列表，最多支持 100 条。
    """

    rules: JSONValue = Field(None, description="rules")
