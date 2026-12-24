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
            **fields: GetBody 定义的关键字参数。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                external_user_id: 必填。微信客户的external_userid，协议字段 external_userid。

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

        service_state 为 3 时须提供 servicer_user_id。

        https://developer.work.weixin.qq.com/document/path/94669

        Args:
            **fields: TransBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                external_user_id: 必填。微信客户的external_userid，协议字段 external_userid。
                service_state: 必填。当前的会话状态，状态定义参考概述中的表格。
                servicer_user_id: 接待人员的userid。第三方应用为密文userid，即open_userid。
                    仅当state=3时有效，协议字段 servicer_userid。

        Returns:
            TransResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/service_state/trans",
            json=self._checked_body(
                TransBody,
                fields,
                any_of=("servicer_user_id",)
                if fields.get("service_state") == 3
                else (),
            ),
            result_processor=response_parser(TransResponse),
        )
