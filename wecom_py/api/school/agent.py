"""家校应用可见范围接口."""

from typing_extensions import Unpack

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import AgentIdParams
from ...models.school.agent import (
    GetAllowScopeResponse,
    SetParentVisibleAgentBody,
    SetParentVisibleAgentResponse,
)
from .. import WorkAPI


class AgentAPI(WorkAPI):
    """管理家校应用可见范围."""

    @renamed_keywords(agentid="agent_id")
    def get_allow_scope(self, *, agent_id: int) -> GetAllowScopeResponse:
        """接口英文名：get_allow_scope.

        该接口用于获取可使用的家长范围。

        https://developer.work.weixin.qq.com/document/path/94895

        Args:
            agent_id: 目标企业应用的 AgentID。

        Returns:
            GetAllowScopeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/agent/get_allow_scope",
            allow_retry=True,
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(GetAllowScopeResponse),
        )

    def set_parent_visible_agent(
        self, **fields: Unpack[SetParentVisibleAgentBody]
    ) -> SetParentVisibleAgentResponse:
        """接口英文名：set_parent_visible_agent.

        该接口用于设置家长可使用的应用。

        https://developer.work.weixin.qq.com/document/path/92822

        Args:
            **fields: SetParentVisibleAgentBody 定义的关键字参数。
                agent_ids: 必填。应用id列表，目前仅支持设置有家校沟通权限的第三方应用。
                    包括小程序应用以及有设置主页的网页应用，协议字段 agentids。
                parent_visible: 必填。true为设置为家长可见，false为取消设置可见。只将agentids列表中的应用加入或者移除可见范围。
                    不在agentids列表中的应用保持原设置。

        Returns:
            SetParentVisibleAgentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/set_parent_visible_agent",
            json=self._checked_body(SetParentVisibleAgentBody, fields),
            result_processor=response_parser(SetParentVisibleAgentResponse),
        )
