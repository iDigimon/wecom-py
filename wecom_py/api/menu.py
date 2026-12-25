"""企业微信 menu 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.menu import CreateBody, GetResponse, _check_menu
from ..models.query import AgentIdParams
from . import WorkAPI


class MenuAPI(WorkAPI):
    """企业微信 menu 资源."""

    @renamed_keywords(agentid="agent_id")
    def create(self, *, agent_id: int, **fields: Unpack[CreateBody]) -> StatusResponse:
        """接口英文名：create.

        该接口用于创建应用菜单。一级菜单须包含 1 到 3 项。

        https://developer.work.weixin.qq.com/document/path/90231

        Args:
            agent_id: 目标企业应用的 AgentID。
            **fields: CreateBody 定义的关键字参数。
                button: 必填。提供 1 至 3 项一级菜单，每项可含 1 至 5 项二级菜单。
                    点击按钮须有 key，网页按钮须有 url，小程序按钮须有 appid 和 pagepath。每项须含 name。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/menu/create",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            json=self._checked_body(CreateBody, fields, check=_check_menu),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(agentid="agent_id")
    def delete(self, *, agent_id: int) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除菜单。

        https://developer.work.weixin.qq.com/document/path/90233

        Args:
            agent_id: 目标企业应用的 AgentID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/menu/delete",
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            allow_retry=False,
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(agentid="agent_id")
    def get(self, *, agent_id: int) -> GetResponse:
        """接口英文名：get.

        该接口用于获取菜单。

        https://developer.work.weixin.qq.com/document/path/90232

        Args:
            agent_id: 目标企业应用的 AgentID。

        Returns:
            当前应用的一级菜单及其子菜单。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/menu/get",
            allow_retry=True,
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            unsupported=("third-party",),
            result_processor=response_parser(GetResponse),
        )
