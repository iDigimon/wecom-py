"""企业微信 kf.service_state 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.kf.service_state import (
    GetBody,
    GetResponse,
    TransBody,
    TransResponse,
)
from .. import WorkAPI


class ServiceStateAPI(WorkAPI):
    """企业微信 kf.service_state 资源."""

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取会话状态。

        https://developer.work.weixin.qq.com/document/path/94669

        Args:
            **fields: GetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id、external_user_id。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/service_state/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    def trans(self, **fields: Unpack[TransBody]) -> TransResponse:
        """接口英文名：trans.

        该接口用于变更会话状态。

        https://developer.work.weixin.qq.com/document/path/94669

        Args:
            **fields: TransBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id、external_user_id、service_state。

        Returns:
            TransResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/service_state/trans",
            json=self._checked_body(TransBody, fields),
            result_processor=response_parser(TransResponse),
        )
