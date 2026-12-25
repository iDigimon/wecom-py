"""企业微信 webhook 接口."""

from typing import Literal

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.request import renamed_keywords, validate_request
from ..core.responses import response_parser
from ..models.multipart import MediaUploadResponse
from ..models.query import WebhookKeyParams, WebhookUploadParams
from ..models.webhook import SendBody
from . import Upload, WorkAPI


class WebhookAPI(WorkAPI):
    """企业微信 webhook 资源."""

    def send(self, *, key: str, **fields: Unpack[SendBody]) -> StatusResponse:
        """接口英文名：send.

        该接口用于通过群机器人 Webhook 发送消息。

        消息类型和对应内容对象必须同时提供。

        https://developer.work.weixin.qq.com/document/path/99110

        Args:
            key: Webhook 地址中的 key，用于标识目标群机器人。
            **fields: SendBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                msg_type: 必填。消息类型，例如 "text"、"image"，须同时提供对应内容，协议字段 msgtype。
                text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
                markdown: msg_type 为 "markdown" 时必填。Markdown 正文，例如 {"content": "通知"}。
                markdown_v2: msg_type 为 "markdown_v2" 时必填。Markdown V2 正文，不支持字体颜色和提醒成员语法。
                    须含 content。
                image: msg_type 为 "image" 时必填。图片编码和原始文件摘要。须含 base64、md5。
                news: msg_type 为 "news" 时必填。图文列表。须含 articles。
                file: msg_type 为 "file" 时必填。文件素材。须含 media_id。
                voice: msg_type 为 "voice" 时必填。语音素材。须含 media_id。
                template_card: msg_type 为 "template_card" 时必填。模板卡片。须含 card_type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            ValidationError: 缺少必填参数或字段值不符合请求模型。
            ValueError: 协议别名冲突或凭据不符合接口要求。
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "POST",
            "/cgi-bin/webhook/send",
            token_param="key",
            identities=("self-built",),
            params=WebhookKeyParams(key=key).to_payload(),
            json=self._checked_body(SendBody, fields, content_key="msg_type"),
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(type="media_type")
    @validate_request
    def upload_media(
        self, *, key: str, media_type: Literal["voice", "file"], media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_media.

        该接口用于为群机器人上传临时文件或语音素材。

        https://developer.work.weixin.qq.com/document/path/99110

        Args:
            key: Webhook 地址中的 key，用于标识目标群机器人。
            media_type: 上传的素材类型，支持 voice、file。
            media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            ValidationError: 缺少必填参数或字段值不符合请求模型。
            ValueError: 协议别名冲突或凭据不符合接口要求。
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._upload(
            "/cgi-bin/webhook/upload_media",
            token_param="key",
            identities=("self-built",),
            params=WebhookUploadParams(key=key, media_type=media_type).to_payload(),
            media=media,
            credential=None,
            result_processor=response_parser(MediaUploadResponse),
        )
