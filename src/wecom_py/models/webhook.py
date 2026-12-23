"""企业微信 webhook 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject
from ..core.models import StatusResponse as StatusResponse
from .multipart import (
    MediaUploadResponse as MediaUploadResponse,
)


class SendBody(TypedDict, total=False):
    """群机器人消息的顶层请求字段.

    Attributes:
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype，必填。
        text: 文本消息内容。
        markdown: Markdown 格式的消息内容。
        markdown_v2: Markdown V2 格式的消息内容。
        image: 图片消息内容。
        news: 图文消息条目。
        file: 文件消息内容。
        voice: 语音消息内容。
        template_card: 具体的模版卡片参数。
    """

    msg_type: Required[Annotated[str, Field(alias="msgtype")]]
    text: JSONObject
    markdown: JSONObject
    markdown_v2: JSONObject
    image: JSONObject
    news: JSONObject
    file: JSONObject
    voice: JSONObject
    template_card: JSONObject
