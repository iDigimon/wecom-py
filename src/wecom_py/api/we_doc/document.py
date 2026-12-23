"""企业微信 we_doc.document 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.we_doc.document import (
    BatchUpdateBody,
    GetBody,
    GetResponse,
)
from .. import WorkAPI


class DocumentAPI(WorkAPI):
    """企业微信 we_doc.document 资源."""

    def batch_update(self, **fields: Unpack[BatchUpdateBody]) -> StatusResponse:
        """接口英文名：batch_update.

        该接口用于编辑文档内容。

        使用 version 指定所编辑的文档版本。

        https://developer.work.weixin.qq.com/document/path/97626

        Args:
            **fields: BatchUpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、requests。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        if "verison" in fields:
            raise ValueError("Use version for this operation")
        return self._request(
            "POST",
            "/cgi-bin/wedoc/document/batch_update",
            json=self._checked_body(BatchUpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取文档数据。

        https://developer.work.weixin.qq.com/document/path/101161

        Args:
            **fields: GetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/document/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )
