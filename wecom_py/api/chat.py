"""个人聊天窗口接口."""

from typing_extensions import Unpack

from ..core.responses import response_parser
from ..models.chat import GetLaunchCodeBody, GetLaunchCodeResponse
from . import WorkAPI


class ChatAPI(WorkAPI):
    """获取打开个人聊天窗口所需的启动码."""

    def get_launch_code(
        self, **fields: Unpack[GetLaunchCodeBody]
    ) -> GetLaunchCodeResponse:
        """接口英文名：get_launch_code.

        该接口用于打开个人聊天窗口schema。

        https://developer.work.weixin.qq.com/document/path/94345

        Args:
            **fields: GetLaunchCodeBody 定义的关键字参数。
                operator_user_id: 必填。当前操作者的userid，协议字段 operator_userid。
                single_chat: 必填。参数数据结构体。须含 userid。

        Returns:
            GetLaunchCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/get_launch_code",
            json=self._checked_body(GetLaunchCodeBody, fields),
            result_processor=response_parser(GetLaunchCodeResponse),
        )
