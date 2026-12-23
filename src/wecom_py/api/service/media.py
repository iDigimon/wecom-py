"""企业微信 service.media 接口."""

from typing import Optional

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ...models.multipart import MediaUploadResponse
from ...models.query import ServiceMediaParams
from .. import Upload, WorkAPI


class MediaAPI(WorkAPI):
    """企业微信 service.media 资源."""

    @renamed_keywords(type="media_type")
    @validate_request
    def upload(
        self, *, media_type: str, attachment_type: Optional[int] = None, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload.

        该接口用于服务商上传临时素材。

        https://developer.work.weixin.qq.com/document/path/99310

        Args:
            media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
            attachment_type: 收银台场景填 3，普通临时素材上传时省略。
            media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._upload(
            "/cgi-bin/service/media/upload",
            params=ServiceMediaParams(
                media_type=media_type, attachment_type=attachment_type
            ).to_payload(),
            media=media,
            credential="provider",
            result_processor=response_parser(MediaUploadResponse),
        )
