"""企业微信 external_contact.batch 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.external_contact.batch import (
    GetByUserBody,
    GetByUserResponse,
)
from .. import WorkAPI


class BatchAPI(WorkAPI):
    """企业微信 external_contact.batch 资源."""

    def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user.

        该接口用于批量获取客户详情。

        https://developer.work.weixin.qq.com/document/path/92994

        Args:
            **fields: GetByUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id_list。

        Returns:
            GetByUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/batch/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )
