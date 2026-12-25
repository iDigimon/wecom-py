"""企业应用分组接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.agent.group import ListGroupResponse, ReplaceGroupBody
from .. import WorkAPI


class GroupAPI(WorkAPI):
    """管理企业应用分组."""

    def list_group(self) -> ListGroupResponse:
        """接口英文名：list_group.

        该接口用于获取企业应用分组列表。

        https://developer.work.weixin.qq.com/document/path/92820

        Returns:
            ListGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/agent/list_group",
            allow_retry=True,
            result_processor=response_parser(ListGroupResponse),
        )

    def replace_group(self, **fields: Unpack[ReplaceGroupBody]) -> StatusResponse:
        """接口英文名：replace_group.

        该接口用于批量设置分组。

        未指定 reset=True 时，须提供 group_list。

        https://developer.work.weixin.qq.com/document/path/92820

        Args:
            **fields: ReplaceGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                reset: 传 True 恢复默认分组排序，传 False 或省略时须提供 group_list。
                group_list: 完整的应用分组列表。传空列表删除所有分组，协议字段 grouplist。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/replace_group",
            json=self._checked_body(
                ReplaceGroupBody,
                fields,
                required=() if fields.get("reset") else ("group_list",),
            ),
            result_processor=response_parser(StatusResponse),
        )
