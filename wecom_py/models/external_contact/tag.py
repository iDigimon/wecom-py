"""企业客户标签与规则组标签的数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, StatusResponse


class CustomerTag(RequestFields, total=False):
    """客户标签定义.

    Attributes:
        name: 必填。标签名称。
        order: 标签排序值。
    """

    name: Required[str]
    order: int


class AddCorpTagBody(TypedDict, total=False):
    """添加企业客户或班级标签的 JSON 业务字段.

    Attributes:
        group_id: 标签组id。
        group_name: 标签组名称，最长为30个字符。
        order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        tag: 客户标签信息。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    group_id: str
    group_name: Annotated[str, Field(max_length=30)]
    order: int
    tag: list[CustomerTag]
    agent_id: Annotated[int, Field(alias="agentid")]


class AddCorpTagResponse(StatusResponse):
    """添加企业客户或班级标签的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: Optional[JSONObject] = Field(None, description="tag_group")


class AddStrategyTagBody(TypedDict, total=False):
    """为指定规则组创建企业客户标签的 JSON 业务字段.

    Attributes:
        strategy_id: 规则组id，必填。
        group_id: 要添加标签的已有标签组 ID。指定后忽略 group_name 和标签组的 order。
        group_name: 标签组名称，最长为30个字符。
        order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        tag: 客户标签信息。
    """

    strategy_id: Required[int]
    group_id: str
    group_name: Annotated[str, Field(max_length=30)]
    order: int
    tag: list[CustomerTag]


class AddStrategyTagResponse(StatusResponse):
    """为指定规则组创建企业客户标签的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: Optional[JSONObject] = Field(None, description="tag_group")


class DelCorpTagBody(TypedDict, total=False):
    """删除企业客户或班级标签的 JSON 业务字段.

    Attributes:
        tag_id: 要删除的标签 ID 列表。
        group_id: 要删除的标签组 ID 列表。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    tag_id: list[str]
    group_id: list[str]
    agent_id: Annotated[int, Field(alias="agentid")]


class DelStrategyTagBody(TypedDict, total=False):
    """删除指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        tag_id: 要删除的标签 ID 列表。
        group_id: 要删除的标签组 ID 列表。
    """

    tag_id: list[str]
    group_id: list[str]


class EditCorpTagBody(TypedDict, total=False):
    """编辑企业客户或班级标签的 JSON 业务字段.

    Attributes:
        id: 标签或标签组的id列表，必填。
        name: 新的标签或标签组名称，最长为30个字符。
        order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    id: Required[Union[str, list[str]]]
    name: Annotated[str, Field(max_length=30)]
    order: int
    agent_id: Annotated[int, Field(alias="agentid")]


class EditStrategyTagBody(TypedDict, total=False):
    """编辑指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        id: 标签或标签组的id，必填。
        name: 新的标签或标签组名称，最长为30个字符。
        order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
    """

    id: Required[str]
    name: Annotated[str, Field(max_length=30)]
    order: int


class GetCorpTagListBody(TypedDict, total=False):
    """获取企业客户或班级标签库的 JSON 业务字段.

    Attributes:
        tag_id: 要查询的标签 ID 列表。未指定筛选条件时返回全部标签。
        group_id: 仅企业客户标签支持。按标签组 ID 列表筛选，传入后忽略 tag_id。
    """

    tag_id: list[str]
    group_id: list[str]


class GetCorpTagListResponse(StatusResponse):
    """获取企业客户或班级标签库的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: Optional[list[JSONObject]] = Field(None, description="标签组列表")


class GetStrategyTagListBody(TypedDict, total=False):
    """获取指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        strategy_id: 规则组id。
        tag_id: 要查询的标签id。
        group_id: 要查询的标签组id，返回该标签组以及其下的所有标签信息。
    """

    strategy_id: int
    tag_id: list[str]
    group_id: list[str]


class GetStrategyTagListResponse(StatusResponse):
    """获取指定规则组下的企业客户标签的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: Optional[list[JSONObject]] = Field(None, description="标签组列表")


class MarkTagBody(TypedDict, total=False):
    """编辑客户企业标签的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        external_user_id: 外部联系人userid，协议字段 external_userid，必填。
        add_tag: 要标记的标签列表。
        remove_tag: 要移除的标签列表。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    add_tag: list[str]
    remove_tag: list[str]
