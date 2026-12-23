"""企业微信 media.media 接口."""

from typing import Literal, Optional, Union, overload

from typing_extensions import Unpack

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ...models.media.media import (
    GetUploadByUrlResultBody,
    GetUploadByUrlResultResponse,
    MediaDownload,
    UploadByUrlBody,
    UploadByUrlResponse,
    UploadImgResponse,
)
from ...models.multipart import MediaUploadResponse
from ...models.query import MediaIdParams, MediaTypeParams, UploadAttachmentParams
from .. import Upload, WorkAPI


class MediaAPI(WorkAPI):
    """企业微信 media.media 资源."""

    @overload
    def get(
        self,
        *,
        media_id: str,
        byte_range: Optional[str] = None,
        with_metadata: Literal[False] = False,
    ) -> bytes: ...

    @overload
    def get(
        self,
        *,
        media_id: str,
        byte_range: Optional[str] = None,
        with_metadata: Literal[True],
    ) -> MediaDownload: ...

    @overload
    def get(
        self, *, media_id: str, byte_range: Optional[str] = None, with_metadata: bool
    ) -> Union[bytes, MediaDownload]: ...

    @validate_request
    def get(
        self,
        *,
        media_id: str,
        byte_range: Optional[str] = None,
        with_metadata: bool = False,
    ) -> Union[bytes, MediaDownload]:
        """接口英文名：get.

        该接口用于下载指定的临时素材。

        https://developer.work.weixin.qq.com/document/path/90254

        Args:
            media_id: 微信为待下载素材分配的媒体 ID。
            byte_range: 要下载的字节范围，按 HTTP Range 请求头格式填写，例如 bytes=0-1023。
            with_metadata: 传 True 时同时返回 HTTP 状态码与响应头，可读取 Content-Range。

        Returns:
            下载文件的原始字节，或带响应信息的 MediaDownload。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/media/get",
            params=MediaIdParams(media_id=media_id).to_payload(),
            headers={"Range": byte_range} if byte_range else {},
            allow_binary=True,
            response_decoder=self.client.response_decoder.media,
            result_processor=(
                self.client.result_processor.media_download
                if with_metadata
                else self.client.result_processor.media_content
            ),
        )

    def get_upload_by_url_result(
        self, **fields: Unpack[GetUploadByUrlResultBody]
    ) -> GetUploadByUrlResultResponse:
        """接口英文名：get_upload_by_url_result.

        该接口用于查询异步任务结果。

        https://developer.work.weixin.qq.com/document/path/96219

        Args:
            **fields: GetUploadByUrlResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id。

        Returns:
            GetUploadByUrlResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/media/get_upload_by_url_result",
            json=self._checked_body(GetUploadByUrlResultBody, fields),
            result_processor=response_parser(GetUploadByUrlResultResponse),
        )

    @renamed_keywords(type="media_type")
    @validate_request
    def upload(self, *, media_type: str, media: Upload) -> MediaUploadResponse:
        """接口英文名：upload.

        该接口用于上传临时素材。

        https://developer.work.weixin.qq.com/document/path/90253

        Args:
            media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
            media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._upload(
            "/cgi-bin/media/upload",
            params=MediaTypeParams(media_type=media_type).to_payload(),
            media=media,
            result_processor=response_parser(MediaUploadResponse),
        )

    @validate_request
    def upload_attachment(
        self, *, media_type: str, attachment_type: int, media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_attachment.

        该接口用于上传附件资源。

        https://developer.work.weixin.qq.com/document/path/95098

        Args:
            media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
            attachment_type: 附件用途，1 表示客户朋友圈，2 表示商品图册。
            media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._upload(
            "/cgi-bin/media/upload_attachment",
            params=UploadAttachmentParams(
                media_type=media_type, attachment_type=attachment_type
            ).to_payload(),
            media=media,
            result_processor=response_parser(MediaUploadResponse),
        )

    def upload_by_url(self, **fields: Unpack[UploadByUrlBody]) -> UploadByUrlResponse:
        """接口英文名：upload_by_url.

        该接口用于生成异步上传任务。

        https://developer.work.weixin.qq.com/document/path/96219

        Args:
            **fields: UploadByUrlBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 scene、type、file_name、url、md5。

        Returns:
            UploadByUrlResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/media/upload_by_url",
            json=self._checked_body(UploadByUrlBody, fields),
            result_processor=response_parser(UploadByUrlResponse),
        )

    @validate_request
    def upload_img(self, *, media: Upload) -> UploadImgResponse:
        """接口英文名：uploadimg.

        该接口用于上传图片。

        https://developer.work.weixin.qq.com/document/path/90256

        Args:
            media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            UploadImgResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._upload(
            "/cgi-bin/media/uploadimg",
            media=media,
            result_processor=response_parser(UploadImgResponse),
        )
