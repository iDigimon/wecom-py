"""企业微信 corp_group.corp 数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictBool, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import AccessTokenResponse as AccessTokenResponse
from ...core.models import BinaryFlag, JSONObject
from ...core.models import StatusResponse as StatusResponse
from ..credentials import DownstreamAgentId, DownstreamCorpId


class GetChainCorpInfoBody(TypedDict, total=False):
    """获取企业上下游通讯录下的企业信息的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        corp_id: 已加入企业id，协议字段 corpid。
        pending_corp_id: 待加入企业id（corpid和pending_corpid至少填一个，同时填corpid生效，协议字段 pending_corpid。
    """

    chain_id: Required[str]
    corp_id: Annotated[str, Field(alias="corpid")]
    pending_corp_id: Annotated[str, Field(alias="pending_corpid")]


class GetChainCorpInfoListBody(TypedDict, total=False):
    """获取企业上下游通讯录分组下的企业详情列表的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        group_id: 分组id。填写此参数返回指定分组，不填则返回全部分组，协议字段 groupid。
        need_pending: 是否需要返回未加入的企业。默认不返回。
        cursor: 开启分页使用，传入返回值next_cursor。
        limit: >0开启分页功能。
    """

    chain_id: Required[str]
    group_id: Annotated[int, Field(alias="groupid")]
    need_pending: bool
    cursor: str
    limit: int


class GetChainCorpInfoListResponse(StatusResponse):
    """获取企业上下游通讯录分组下的企业详情列表的返回字段.

    Attributes:
        has_more: 开启分页时告知是否还有更多记录。
        next_cursor: 下次请求时应传入的cursor。
        group_corps: 分组列表数据。
    """

    has_more: Optional[StrictBool] = Field(
        None, description="开启分页时告知是否还有更多记录"
    )
    next_cursor: Optional[str] = Field(None, description="下次请求时应传入的cursor")
    group_corps: Optional[list[JSONObject]] = Field(None, description="分组列表数据")


class GetChainCorpInfoResponse(StatusResponse):
    """获取企业上下游通讯录下的企业信息的返回字段.

    Attributes:
        corp_name: 企业名称。
        qualification_status: 企业是否验证或认证，1表示未验证，2表示已验证，3表示已认证，已加入的企业返回。
        custom_id: 上下游企业自定义id，返回批量导入上下游联系人时指定的企业自定义id，如未指定则该字段为空。
        group_id: 企业所属上下游的分组id，协议字段 groupid。
        is_joined: 企业是否已加入。
    """

    corp_name: Optional[str] = Field(None, description="企业名称")
    qualification_status: Optional[StrictInt] = Field(
        None,
        description="企业是否验证或认证，1表示未验证，2表示已验证，3表示已认证，已加入的企业返回",
    )
    custom_id: Optional[str] = Field(
        None,
        description="上下游企业自定义id，返回批量导入上下游联系人时指定的企业自定义id，如未指定则该字段为空",
    )
    group_id: Optional[Union[StrictInt, str]] = Field(
        None, alias="groupid", description="企业所属上下游的分组id"
    )
    is_joined: Optional[Union[StrictBool, StrictInt]] = Field(
        None, description="企业是否已加入"
    )


class GetChainGroupBody(TypedDict, total=False):
    """获取上下游通讯录分组的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        group_id: 分组id。填写此参数返回指定分组，不填则返回全部分组，协议字段 groupid。
    """

    chain_id: Required[str]
    group_id: Annotated[int, Field(alias="groupid")]


class GetChainGroupResponse(StatusResponse):
    """获取上下游通讯录分组的返回字段.

    Attributes:
        groups: 分组列表数据。
    """

    groups: Optional[list[JSONObject]] = Field(None, description="分组列表数据")


class GetChainListResponse(StatusResponse):
    """获取上下游列表的返回字段.

    Attributes:
        chains: 企业上下游列表。
    """

    chains: Optional[list[JSONObject]] = Field(None, description="企业上下游列表")


class GetChainUserCustomIdBody(TypedDict, total=False):
    """查询成员自定义id的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        corp_id: 已加入企业id，协议字段 corpid，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    chain_id: Required[str]
    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetChainUserCustomIdResponse(StatusResponse):
    """查询成员自定义id的返回字段.

    Attributes:
        user_custom_id: 成员自定义 id。
    """

    user_custom_id: Optional[str] = Field(None, description="成员自定义 id")


class ListAppShareInfoBody(TypedDict, total=False):
    """获取应用共享信息的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
        business_type: 填0则为企业互联/局校互联，填1则表示上下游企业。
        corp_id: 下级/下游企业corpid，若指定该参数则表示拉取该下级/下游企业的应用共享信息，协议字段 corpid。
        limit: 返回的最大记录数，整型，最大值100，默认情况或者值为0表示下拉取全量数据，建议分页拉取或者通过指定corpid参数拉取。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    business_type: BinaryFlag
    corp_id: Annotated[str, Field(alias="corpid")]
    limit: Annotated[int, Field(le=100)]
    cursor: str


class ListAppShareInfoResponse(StatusResponse):
    """获取应用共享信息的返回字段.

    Attributes:
        ending: 1表示拉取完毕，0表示数据没有拉取完。
        corp_list: 应用共享信息。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
    """

    ending: Optional[StrictInt] = Field(
        None, description="1表示拉取完毕，0表示数据没有拉取完"
    )
    corp_list: Optional[list[JSONObject]] = Field(None, description="应用共享信息")
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )


class RemoveCorpBody(TypedDict, total=False):
    """移除企业的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id，必填。
        corp_id: 需要移除的下游企业corpid，协议字段 corpid。
        pending_corp_id: 需要移除的未加入下游企业corpid，corpid和pending_corpid至少填一个，都填corpid生效，协议字段 pending_corpid。
    """

    chain_id: Required[str]
    corp_id: Annotated[str, Field(alias="corpid")]
    pending_corp_id: Annotated[str, Field(alias="pending_corpid")]


class GetTokenRequestBody(TypedDict):
    """Get Token Request Body 字段.

    Attributes:
        corp_id: 已授权的下级或下游企业 ID，协议字段 corpid，不能全为空白。
        agent_id: 企业应用标识，协议字段 agentid，必须为正整数。
        business_type: 填0则为企业互联/局校互联，填1则表示上下游企业，默认0。
    """

    corp_id: Annotated[DownstreamCorpId, Field(alias="corpid")]
    agent_id: Annotated[DownstreamAgentId, Field(alias="agentid")]
    business_type: BinaryFlag
