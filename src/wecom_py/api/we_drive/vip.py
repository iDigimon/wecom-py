"""企业微信 we_drive.vip 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.responses import response_parser
from ...models.we_drive.vip import (
    BatchAddBody,
    BatchAddResponse,
    BatchDelBody,
    BatchDelResponse,
    ListBody,
    ListResponse,
)
from .. import WorkAPI


class VipAPI(WorkAPI):
    """企业微信 we_drive.vip 资源."""

    def batch_add(self, **fields: Unpack[BatchAddBody]) -> BatchAddResponse:
        """接口英文名：batch_add.

        该接口用于分配高级功能账号。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99512

        Args:
            **fields: BatchAddBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id_list。

        Returns:
            BatchAddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/vip/batch_add",
            json=self._checked_body(BatchAddBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BatchAddResponse),
        )

    def batch_del(self, **fields: Unpack[BatchDelBody]) -> BatchDelResponse:
        """接口英文名：batch_del.

        该接口用于取消高级功能账号。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99513

        Args:
            **fields: BatchDelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id_list。

        Returns:
            BatchDelResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/vip/batch_del",
            json=self._checked_body(BatchDelBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BatchDelResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取高级功能账号列表。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99514

        Args:
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/vip/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )
