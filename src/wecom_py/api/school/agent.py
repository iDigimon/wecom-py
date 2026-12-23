"""企业微信 school.agent 接口."""

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import AgentIdParams
from ...models.school.agent import GetAllowScopeResponse
from .. import WorkAPI


class AgentAPI(WorkAPI):
    """企业微信 school.agent 资源."""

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
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(GetAllowScopeResponse),
        )
