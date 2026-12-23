"""企业微信 id_convert.batch 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.id_convert.batch import (
    ExternalUserIdToPendingIdBody,
    ExternalUserIdToPendingIdResponse,
)
from .. import WorkAPI


class BatchAPI(WorkAPI):
    """企业微信 id_convert.batch 资源."""

    def external_user_id_to_pending_id(
        self, **fields: Unpack[ExternalUserIdToPendingIdBody]
    ) -> ExternalUserIdToPendingIdResponse:
        """接口英文名：external_userid_to_pending_id.

        该接口用于external_userid查询pending_id。

        仅第三方应用或代开发应用可调用。

        https://developer.work.weixin.qq.com/document/path/95900

        Args:
            **fields: ExternalUserIdToPendingIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id。

        Returns:
            ExternalUserIdToPendingIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/batch/external_userid_to_pending_id",
            json=self._checked_body(ExternalUserIdToPendingIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(ExternalUserIdToPendingIdResponse),
        )
