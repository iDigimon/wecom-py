"""企业微信 webhook 数据模型."""

from typing import Annotated, Literal

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import RequestFields
from ..core.models import StatusResponse as StatusResponse
from .message_content import CardContent, MediaMessage
from .multipart import (
    MediaUploadResponse as MediaUploadResponse,
)


class WebhookText(RequestFields, total=False):
    """群机器人文本消息.

    Attributes:
        content: 必填。UTF-8 文本，最多 2048 字节。
        mentioned_list: 提醒的成员 UserID 列表，用 @all 提醒全部成员。
        mentioned_mobile_list: 按手机号提醒的群成员列表。
    """

    content: Required[str]
    mentioned_list: list[str]
    mentioned_mobile_list: list[str]


class WebhookMarkdown(RequestFields, total=False):
    """群机器人格式化消息.

    Attributes:
        content: 必填。UTF-8 格式的 Markdown 正文，最多 4096 字节。
    """

    content: Required[str]


class WebhookImage(RequestFields, total=False):
    """群机器人图片消息.

    Attributes:
        base64: 必填。图片文件的 Base64 编码。
        md5: 必填。编码前图片原始字节的 MD5 摘要。
    """

    base64: Required[str]
    md5: Required[str]


class WebhookArticle(RequestFields, total=False):
    """群机器人图文条目.

    Attributes:
        title: 必填。标题，最多 128 字节。
        url: 必填。点击文章后打开的地址。
        description: 摘要，最多 512 字节。
        picurl: JPG 或 PNG 封面图链接。
    """

    title: Required[str]
    url: Required[str]
    description: str
    picurl: str


class WebhookNews(RequestFields, total=False):
    """群机器人图文消息.

    Attributes:
        articles: 必填。一次发送 1 至 8 篇文章。
    """

    articles: Required[list[WebhookArticle]]


class WebhookCard(CardContent, total=False):
    """群机器人模板卡片.

    Attributes:
        card_type: 必填。文本通知或图文展示。
    """

    card_type: Required[Literal["text_notice", "news_notice"]]


MessageType = Literal[
    "text", "markdown", "markdown_v2", "image", "news", "file", "voice", "template_card"
]


class SendBody(TypedDict, total=False):
    """群机器人消息的顶层请求字段.

    Attributes:
        msg_type: 消息类型，例如 "text"、"image"，须同时提供对应内容，协议字段 msgtype，必填。
        text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
        markdown: msg_type 为 "markdown" 时必填。Markdown 正文，例如 {"content": "通知"}。
        markdown_v2: msg_type 为 "markdown_v2" 时必填。Markdown V2 正文，不支持字体颜色和提醒成员语法。
        image: msg_type 为 "image" 时必填。图片编码和原始文件摘要。
        news: msg_type 为 "news" 时必填。图文列表。
        file: msg_type 为 "file" 时必填。文件素材。
        voice: msg_type 为 "voice" 时必填。语音素材。
        template_card: msg_type 为 "template_card" 时必填。模板卡片。
    """

    msg_type: Required[Annotated[MessageType, Field(alias="msgtype")]]
    text: WebhookText
    markdown: WebhookMarkdown
    markdown_v2: WebhookMarkdown
    image: WebhookImage
    news: WebhookNews
    file: MediaMessage
    voice: MediaMessage
    template_card: WebhookCard
