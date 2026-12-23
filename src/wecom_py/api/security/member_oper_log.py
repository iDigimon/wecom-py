"""企业微信 security.member_oper_log 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.security.member_oper_log import (
    ListBody,
    ListResponse,
)
from .. import WorkAPI


class MemberOperLogAPI(WorkAPI):
    """企业微信 security.member_oper_log 资源."""

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取成员操作记录。

        https://developer.work.weixin.qq.com/document/path/100178

        Args:
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/member_oper_log/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )
