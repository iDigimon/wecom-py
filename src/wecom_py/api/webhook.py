"""企业微信 webhook 接口."""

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
            **fields: SendBody 消息字段，须提供 msg_type 和对应的内容对象。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        kind = fields.get("msg_type", fields.get("msgtype"))
        return self._request(
            "POST",
            "/cgi-bin/webhook/send",
            params=WebhookKeyParams(key=key).to_payload(),
            json=self._checked_body(
                SendBody, fields, required=(kind,) if isinstance(kind, str) else ()
            ),
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(type="media_type")
    @validate_request
    def upload_media(
        self, *, key: str, media_type: str, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_media.

        该接口用于为群机器人上传临时文件或语音素材。

        https://developer.work.weixin.qq.com/document/path/99110

        Args:
            key: Webhook 地址中的 key，用于标识目标群机器人。
            media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
            media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._upload(
            "/cgi-bin/webhook/upload_media",
            params=WebhookUploadParams(key=key, media_type=media_type).to_payload(),
            media=media,
            credential=None,
            result_processor=response_parser(MediaUploadResponse),
        )
