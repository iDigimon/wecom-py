"""企业微信 msg_audit.group_chat 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.msg_audit.group_chat import GetBody, GetResponse
from .. import WorkAPI


class GroupChatAPI(WorkAPI):
    """企业微信 msg_audit.group_chat 资源."""

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取会话内容存档内部群信息。

        https://developer.work.weixin.qq.com/document/path/92951

        Args:
            **fields: GetBody 定义的关键字参数。
                room_id: 必填。待查询的群id，协议字段 roomid。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/msgaudit/groupchat/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )
