"""文档图片与文件上传接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.we_doc.file import (
    FileUploadBody,
    FileUploadFinishBody,
    FileUploadFinishResponse,
    FileUploadInitBody,
    FileUploadInitResponse,
    FileUploadPartBody,
    FileUploadResponse,
    ImageUploadBody,
    ImageUploadResponse,
)
from .. import WorkAPI


class FileAPI(WorkAPI):
    """上传文档图片和文件，支持分块上传."""

    def file_upload(self, **fields: Unpack[FileUploadBody]) -> FileUploadResponse:
        """接口英文名：file_upload.

        该接口用于上传文档文件。

        https://developer.work.weixin.qq.com/document/path/101870

        Args:
            **fields: FileUploadBody 定义的关键字参数。
                doc_id: 必填。文档id，通过创建后获得，协议字段 docid。
                file_name: 必填。文件名字（注意：文件名最多填255个字符, 英文算1个, 汉字算2个）。
                file_base64_content: 必填。Base64 编码的文件内容。

        Returns:
            FileUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/file_upload",
            json=self._checked_body(FileUploadBody, fields),
            result_processor=response_parser(FileUploadResponse),
        )

    def file_upload_finish(
        self, **fields: Unpack[FileUploadFinishBody]
    ) -> FileUploadFinishResponse:
        """接口英文名：file_upload_finish.

        该接口用于分块上传完成。

        https://developer.work.weixin.qq.com/document/path/101871

        Args:
            **fields: FileUploadFinishBody 定义的关键字参数。
                upload_key: 必填。文件上传凭证。不命中秒传时返回，作为file_upload_part参数。

        Returns:
            FileUploadFinishResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/file_upload_finish",
            json=self._checked_body(FileUploadFinishBody, fields),
            result_processor=response_parser(FileUploadFinishResponse),
        )

    def file_upload_init(
        self, **fields: Unpack[FileUploadInitBody]
    ) -> FileUploadInitResponse:
        """接口英文名：file_upload_init.

        该接口用于分块上传初始化。

        https://developer.work.weixin.qq.com/document/path/101871

        Args:
            **fields: FileUploadInitBody 定义的关键字参数。
                doc_id: 必填。文档id，通过创建后获得，协议字段 docid。
                file_name: 必填。文件名字。
                size: 必填。文件大小。最大支持20G。
                block_sha: 必填。文件分块累积sha值，按分块顺序填入数组。

        Returns:
            FileUploadInitResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/file_upload_init",
            json=self._checked_body(FileUploadInitBody, fields),
            result_processor=response_parser(FileUploadInitResponse),
        )

    def file_upload_part(self, **fields: Unpack[FileUploadPartBody]) -> StatusResponse:
        """接口英文名：file_upload_part.

        该接口用于分块上传文件。

        https://developer.work.weixin.qq.com/document/path/101871

        Args:
            **fields: FileUploadPartBody 定义的关键字参数。
                upload_key: 必填。文件上传凭证。不命中秒传时返回，作为file_upload_part参数。
                index: 必填。文件分块号。文件内容按2M分块，从1开始。
                file_base64_content: 必填。分块的文件内容base64。
                    （注意：只需要填入文件内容的Base64，
                    不需要添加任何如："data:application/x-javascript;base64" 的数据类型描述信息）。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/file_upload_part",
            json=self._checked_body(FileUploadPartBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def image_upload(self, **fields: Unpack[ImageUploadBody]) -> ImageUploadResponse:
        """接口英文名：image_upload.

        该接口用于上传文档图片。

        https://developer.work.weixin.qq.com/document/path/99933

        Args:
            **fields: ImageUploadBody 定义的关键字参数。
                doc_id: 必填。文档ID，通过创建后获得，协议字段 docid。
                base64_content: 必填。base64之后的图片内容。

        Returns:
            ImageUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/image_upload",
            json=self._checked_body(ImageUploadBody, fields),
            result_processor=response_parser(ImageUploadResponse),
        )
