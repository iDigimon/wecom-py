"""企业微信 app_chat 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import BinaryFlag, JSONObject, RequestFields
from ..core.models import StatusResponse as StatusResponse
from .message_content import (
    MaterialNews,
    MediaMessage,
    NewsMessage,
    TextCard,
    TextMessage,
    VideoMessage,
)


class ChatText(RequestFields, total=False):
    """群聊文本消息.

    Attributes:
        content: 必填。消息正文。
        mentioned_list: 提醒成员的 UserID 列表。
    """

    content: Required[str]
    mentioned_list: list[str]


class CreateBody(TypedDict, total=False):
    """创建群聊会话的 JSON 业务字段.

    Attributes:
        name: 群聊名，最多50个utf8字符，超过将截断。
        owner: 指定群主的id。如果不指定，系统会随机从userlist中选一人作为群主。
        user_list: 群成员id列表。至少2人，至多2000人，协议字段 userlist，必填。
        chat_id: 群聊的唯一标志，不能与已有的群重复；字符串类型，最长32个字符。只允许字符0-9及字母a-zA-Z。如果不填，系统会随机生成群id，协议字段 chatid。
    """

    name: str
    owner: str
    user_list: Required[
        Annotated[list[str], Field(alias="userlist", min_length=2, max_length=2000)]
    ]
    chat_id: Annotated[str, Field(alias="chatid", max_length=32)]


class CreateResponse(StatusResponse):
    """创建群聊会话的返回字段.

    Attributes:
        chat_id: 群聊的唯一标志，协议字段 chatid。
    """

    chat_id: Optional[str] = Field(None, alias="chatid", description="群聊的唯一标志")


class GetResponse(StatusResponse):
    """获取群聊会话的返回字段.

    Attributes:
        chat_info: 群聊信息。
    """

    chat_info: Optional[JSONObject] = Field(None, description="群聊信息")


class UpdateBody(TypedDict, total=False):
    """修改群聊会话的 JSON 业务字段.

    Attributes:
        chat_id: 群聊id，协议字段 chatid，必填。
        name: 新的群聊名。若不需更新，请忽略此参数。最多50个utf8字符，超过将截断。
        owner: 新群主的id。若不需更新，请忽略此参数。课程群聊群主必须拥有课程群创建权限，del_user_list包含群主时本字段必填。
        add_user_list: 添加成员的id列表。
        del_user_list: 踢出成员的id列表。
    """

    chat_id: Required[Annotated[str, Field(alias="chatid")]]
    name: str
    owner: str
    add_user_list: list[str]
    del_user_list: list[str]


class SendBody(TypedDict, total=False):
    """群聊消息的顶层请求字段.

    Attributes:
        chat_id: 群聊id，协议字段 chatid。
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype。
        text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
        image: msg_type 为 "image" 时必填。图片素材。
        voice: msg_type 为 "voice" 时必填。语音素材。
        video: msg_type 为 "video" 时必填。视频素材及说明。
        file: msg_type 为 "file" 时必填。文件素材。
        text_card: msg_type 为 "textcard" 时必填。文本卡片，协议字段 textcard。
        news: msg_type 为 "news" 时必填。图文列表。
        mp_news: msg_type 为 "mpnews" 时必填。图文素材，协议字段 mpnews。
        markdown: msg_type 为 "markdown" 时必填。Markdown 正文。
        safe: 表示是否是保密消息，0表示否，1表示是，默认0。
    """

    chat_id: Required[Annotated[str, Field(alias="chatid")]]
    msg_type: Required[
        Annotated[
            Literal[
                "text",
                "image",
                "voice",
                "video",
                "file",
                "textcard",
                "news",
                "mpnews",
                "markdown",
            ],
            Field(alias="msgtype"),
        ]
    ]
    text: ChatText
    image: MediaMessage
    voice: MediaMessage
    video: VideoMessage
    file: MediaMessage
    text_card: Annotated[TextCard, Field(alias="textcard")]
    news: NewsMessage
    mp_news: Annotated[MaterialNews, Field(alias="mpnews")]
    markdown: TextMessage
    safe: BinaryFlag
