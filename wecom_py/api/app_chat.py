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
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_list: 必填。群成员id列表。至少2人，至多2000人，协议字段 userlist。
                name: 群聊名，最多50个utf8字符，超过将截断。
                owner: 指定群主的id。如果不指定，系统会随机从userlist中选一人作为群主。
                chat_id: 群聊的唯一标志，不能与已有的群重复；字符串类型，最长32个字符。只允许字符0-9及字母a-zA-Z。
                    如果不填，系统会随机生成群id，协议字段 chatid。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/create",
            identities=("self-built",),
            json=self._checked_body(CreateBody, fields),
            unsupported=("customized", "third-party"),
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
            allow_retry=True,
            identities=("self-built",),
            params=ChatIdParams(chat_id=chat_id).to_payload(),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetResponse),
        )

    def send(self, **fields: Unpack[SendBody]) -> StatusResponse:
        """接口英文名：send.

        该接口用于应用推送消息。

        须提供群聊 ID、消息类型和对应内容。

        https://developer.work.weixin.qq.com/document/path/90248

        Args:
            **fields: SendBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chat_id: 必填。群聊id，协议字段 chatid。
                msg_type: 必填。消息类型，须与消息内容字段相匹配，协议字段 msgtype。
                text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
                image: msg_type 为 "image" 时必填。图片素材。须含 media_id。
                voice: msg_type 为 "voice" 时必填。语音素材。须含 media_id。
                video: msg_type 为 "video" 时必填。视频素材及说明。须含 media_id。
                file: msg_type 为 "file" 时必填。文件素材。须含 media_id。
                text_card: msg_type 为 "textcard" 时必填。文本卡片，协议字段 textcard。
                    须含 title、description、url。
                news: msg_type 为 "news" 时必填。图文列表。须含 articles。
                mp_news: msg_type 为 "mpnews" 时必填。图文素材，协议字段 mpnews。须含 articles。
                markdown: msg_type 为 "markdown" 时必填。Markdown 正文。须含 content。
                safe: 表示是否是保密消息，0表示否，1表示是，默认0。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/send",
            identities=("self-built",),
            json=self._checked_body(SendBody, fields, content_key="msg_type"),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改群聊会话。

        https://developer.work.weixin.qq.com/document/path/98913

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chat_id: 必填。群聊id，协议字段 chatid。
                name: 新的群聊名。若不需更新，请忽略此参数。最多50个utf8字符，超过将截断。
                owner: 新群主的id。若不需更新，请忽略此参数。课程群聊群主必须拥有课程群创建权限，del_user_list包含群主时本字段必填。
                add_user_list: 添加成员的id列表。
                del_user_list: 踢出成员的id列表。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/appchat/update",
            identities=("self-built",),
            json=self._checked_body(UpdateBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
