"""企业微信 app_chat 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.app_chat import (
    CreateBody,
    CreateResponse,
    GetResponse,
    SendBody,
    UpdateBody,
)
from ..models.query import ChatIdParams
from . import WorkAPI


class AppChatAPI(WorkAPI):
    """企业微信 app_chat 资源."""

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建群聊会话。

        https://developer.work.weixin.qq.com/document/path/90245

        Args:
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_list。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(chatid="chat_id")
    def get(self, *, chat_id: str) -> GetResponse:
        """接口英文名：get.

        该接口用于获取群聊会话。

        https://developer.work.weixin.qq.com/document/path/98914

        Args:
            chat_id: 要查询的群聊 ID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/appchat/get",
            params=ChatIdParams(chat_id=chat_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def send(self, **fields: Unpack[SendBody]) -> StatusResponse:
        """接口英文名：send.

        该接口用于应用推送消息。

        https://developer.work.weixin.qq.com/document/path/90248

        Args:
            **fields: SendBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/send",
            json=self._checked_body(SendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改群聊会话。

        https://developer.work.weixin.qq.com/document/path/98913

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chat_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
