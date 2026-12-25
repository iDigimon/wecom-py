"""临时素材上传与下载接口."""

from typing import Literal, Optional, Union, overload

from typing_extensions import Unpack

from ..core.models import IntOption
from ..core.request import renamed_keywords, validate_request
from ..core.responses import response_parser
from ..models.media import (
    GetUploadByUrlResultBody,
    GetUploadByUrlResultResponse,
    MediaDownload,
    UploadByUrlBody,
    UploadByUrlResponse,
    UploadImgResponse,
)
from ..models.multipart import MediaUploadResponse
from ..models.query import MediaIdParams, MediaTypeParams, UploadAttachmentParams
from . import Upload, WorkAPI


class MediaAPI(WorkAPI):
    """上传和下载企业微信素材."""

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
            dedicated=True,
            allow_retry=True,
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

    def get_js_sdk(self, *, media_id: str) -> bytes:
        """接口英文名：jssdk.

        该接口用于获取高清语音素材。

        https://developer.work.weixin.qq.com/document/path/90255

        Args:
            media_id: 微信为待下载素材分配的媒体 ID。

        Returns:
            下载文件的原始字节。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/media/get/jssdk",
            dedicated=True,
            allow_retry=True,
            params=MediaIdParams(media_id=media_id).to_payload(),
            allow_binary=True,
            response_decoder=self.client.response_decoder.media,
            result_processor=self.client.result_processor.media_content,
        )

    def get_upload_by_url_result(
        self, **fields: Unpack[GetUploadByUrlResultBody]
    ) -> GetUploadByUrlResultResponse:
        """接口英文名：get_upload_by_url_result.

        该接口用于查询异步任务结果。

        https://developer.work.weixin.qq.com/document/path/96219

        Args:
            **fields: GetUploadByUrlResultBody 定义的关键字参数。
                job_id: 必填。任务id。可通过此jobid查询结果，协议字段 jobid。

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
    def upload(
        self, *, media_type: Literal["image", "voice", "video", "file"], media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload.

        该接口用于上传临时素材。

        https://developer.work.weixin.qq.com/document/path/90253

        Args:
            media_type: 上传的素材类型，支持 image、voice、video、file。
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

    @overload
    def upload_attachment(
        self,
        *,
        media_type: Literal["image"],
        attachment_type: Literal[1, 2],
        media: Upload,
    ) -> MediaUploadResponse: ...

    @overload
    def upload_attachment(
        self,
        *,
        media_type: Literal["video"],
        attachment_type: Literal[1],
        media: Upload,
    ) -> MediaUploadResponse: ...

    @validate_request
    def upload_attachment(
        self,
        *,
        media_type: Literal["image", "video"],
        attachment_type: IntOption[Literal[1, 2]],
        media: Upload,
    ) -> MediaUploadResponse:
        """接口英文名：upload_attachment.

        该接口用于上传附件资源。

        https://developer.work.weixin.qq.com/document/path/95098

        Args:
            media_type: 朋友圈支持 image 和 video，商品图册只支持 image。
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
            **fields: UploadByUrlBody 定义的关键字参数。
                scene: 必填。传 1 上传客户联系入群欢迎语素材。
                type: 必填。媒体类型，video 表示视频，file 表示普通文件。
                file_name: 必填。文件名，标识文件展示的名称。比如，使用该media_id发消息时，展示的文件名由该字段控制。
                    不超过128字节，协议字段 filename。
                url: 必填。目标资源地址。
                md5: 必填。文件md5。对比从url下载下来的文件md5是否一致。不超过32字节。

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
