"""企业微信 app_chat 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, JSONValue
from ..core.models import StatusResponse as StatusResponse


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
    user_list: Required[Annotated[list[str], Field(alias="userlist")]]
    chat_id: Annotated[str, Field(alias="chatid")]


class CreateResponse(StatusResponse):
    """创建群聊会话的返回字段.

    Attributes:
        chat_id: 群聊的唯一标志，协议字段 chatid。
    """

    chat_id: JSONValue = Field(None, alias="chatid", description="群聊的唯一标志")


class GetResponse(StatusResponse):
    """获取群聊会话的返回字段.

    Attributes:
        chat_info: 群聊信息。
    """

    chat_info: JSONValue = Field(None, description="群聊信息")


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
        text: 文本消息内容。
        image: 图片消息内容。
        voice: 语音消息内容。
        video: 视频消息内容。
        file: 文件消息内容。
        text_card: 文本卡片消息内容，协议字段 textcard。
        news: 图文消息条目。
        mp_news: 图文素材消息内容，协议字段 mpnews。
        markdown: Markdown 格式的消息内容。
        safe: 表示是否是保密消息，0表示否，1表示是，默认0。
    """

    chat_id: Annotated[str, Field(alias="chatid")]
    msg_type: Annotated[str, Field(alias="msgtype")]
    text: JSONObject
    image: JSONObject
    voice: JSONObject
    video: JSONObject
    file: JSONObject
    text_card: Annotated[JSONObject, Field(alias="textcard")]
    news: JSONObject
    mp_news: Annotated[JSONObject, Field(alias="mpnews")]
    markdown: JSONObject
    safe: int
