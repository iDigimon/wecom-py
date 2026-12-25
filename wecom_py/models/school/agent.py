"""家校应用可见范围的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class GetAllowScopeResponse(StatusResponse):
    """获取可使用的家长范围的返回字段.

    Attributes:
        allow_scope: 可在微信「学校通知-学校应用」使用该应用的家长范围。
    """

    allow_scope: Optional[JSONObject] = Field(
        None, description="可在微信「学校通知-学校应用」使用该应用的家长范围"
    )


class SetParentVisibleAgentBody(TypedDict, total=False):
    """设置家长可使用的应用的 JSON 业务字段.

    Attributes:
        agent_ids: 应用id列表，目前仅支持设置有家校沟通权限的第三方应用。包括小程序应用以及有设置主页的网页应用，协议字段 agentids，必填。
        parent_visible: true为设置为家长可见，false为取消设置可见。只将agentids列表中的应用加入或者移除可见范围。不在agentids列表中的应用保持原设置，必填。
    """

    agent_ids: Required[Annotated[list[int], Field(alias="agentids")]]
    parent_visible: Required[bool]


class SetParentVisibleAgentResponse(StatusResponse):
    """设置家长可使用的应用的返回字段.

    Attributes:
        invalid_agent_ids: 不合法的agentid列表，包含不存在的agentid、不符合设置规则的agentid以及无权限设置的agentid，协议字段 invalid_agentids。
    """

    invalid_agent_ids: Optional[list[StrictInt]] = Field(
        None,
        alias="invalid_agentids",
        description="不合法的agentid列表，包含不存在的agentid、不符合设置规则的agentid以及无权限设置的agentid",
    )
