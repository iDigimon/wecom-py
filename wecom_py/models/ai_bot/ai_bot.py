"""企业微信 ai_bot.ai_bot 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, max_utf8_bytes
from ...core.models import StatusResponse as StatusResponse
from ..credentials import (
    BotTokenResponse as BotTokenResponse,
)
from ..message_content import TemplateCard


class BotFeedback(RequestFields, total=False):
    """智能机器人反馈配置.

    Attributes:
        id: 关联反馈的标识。
    """

    id: str


class BotMarkdown(RequestFields, total=False):
    """机器人回复的格式化内容.

    Attributes:
        content: 必填。Markdown 正文，最多 20480 个 UTF-8 字节。
        feedback: 消息反馈配置。
    """

    content: Required[str]
    feedback: BotFeedback


class BotCard(TemplateCard, total=False):
    """机器人回复的模板卡片.

    Attributes:
        feedback: 接收用户反馈的配置。
    """

    feedback: BotFeedback


class GetCompatSyncResponse(StatusResponse):
    """查询群聊同步开关的返回字段.

    Attributes:
        stop_compat_from_channel: 布尔值。
    """

    stop_compat_from_channel: Optional[bool] = Field(None, description="布尔值")


class SetCompatSyncBody(TypedDict, total=False):
    """修改群聊同步开关的 JSON 业务字段.

    Attributes:
        stop_compat_from_channel: `true`：停止「群聊通道」同步；`false`：恢复「群聊通道」同步，必填。
    """

    stop_compat_from_channel: Required[bool]


class UploadMediaChunkBody(TypedDict, total=False):
    """上传分片的 JSON 业务字段.

    Attributes:
        upload_id: 本次上传操作的 ID，用于后续分片上传和完成上传，必填。
        chunk_index: 分片序号，从 0 开始，必填。
        base64_data: 分片内容经过 Base64 编码后的数据，编码前单个分片不超过 512KB，必填。
    """

    upload_id: Required[str]
    chunk_index: Required[int]
    base64_data: Required[str]


class UploadMediaFinishBody(TypedDict, total=False):
    """完成上传的 JSON 业务字段.

    Attributes:
        upload_id: 本次上传操作的 ID，用于后续分片上传和完成上传，必填。
    """

    upload_id: Required[str]


class UploadMediaFinishResponse(StatusResponse):
    """完成上传的返回字段.

    Attributes:
        type: 文件类型。
        media_id: 媒体文件唯一标识，**3 天内有效**，用于发帖/评论时在 `inline_file_list` 中引用。
        created_at: 媒体文件上传时间戳。
    """

    type: Optional[str] = Field(None, description="文件类型")
    media_id: Optional[str] = Field(
        None,
        description="媒体文件唯一标识，**3 天内有效**，用于发帖/评论时在 `inline_file_list` 中引用",
    )
    created_at: Optional[int] = Field(None, description="媒体文件上传时间戳")


class UploadMediaInitBody(TypedDict, total=False):
    """上传初始化的 JSON 业务字段.

    Attributes:
        type: 文件类型：`file`（普通文件）/ `image`（图片）/ `voice`（语音）/ `video`（视频），必填。
        file_name: 文件名，不超过 256 字节，协议字段 filename，必填。
        total_size: 文件总大小（字节）。图片不超过 10MB，语音不超过 2MB，视频不超过 10MB，普通文件不超过 20MB，必填。
        total_chunks: 分片数量，不超过 100 个，必填。
        md5: 文件 MD5，服务端合并后校验完整性。
    """

    type: Required[Literal["file", "image", "voice", "video"]]
    file_name: Required[Annotated[str, Field(alias="filename"), max_utf8_bytes(256)]]
    total_size: Required[int]
    total_chunks: Required[int]
    md5: str


class UploadMediaInitResponse(StatusResponse):
    """上传初始化的返回字段.

    Attributes:
        upload_id: 本次上传操作的 ID，用于后续分片上传和完成上传。
    """

    upload_id: Optional[str] = Field(
        None, description="本次上传操作的 ID，用于后续分片上传和完成上传"
    )


class ResponseBody(TypedDict, total=False):
    """智能机器人回复消息的顶层请求字段.

    Attributes:
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype。
        markdown: msg_type 为 "markdown" 时必填。Markdown 正文。
        template_card: msg_type 为 "template_card" 时必填。模板卡片。
        to_ai_assistant: 仅智能助理场景传入。嵌套键按智能助理回复协议填写。
    """

    msg_type: Required[
        Annotated[Literal["markdown", "template_card"], Field(alias="msgtype")]
    ]
    markdown: BotMarkdown
    template_card: BotCard
    to_ai_assistant: JSONObject
