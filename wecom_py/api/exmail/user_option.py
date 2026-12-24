"""企业微信 exmail.user_option 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.exmail.user_option import (
    GetBody,
    GetResponse,
    UpdateBody,
)
from .. import WorkAPI


class UserOptionAPI(WorkAPI):
    """企业微信 exmail.user_option 资源."""

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取用户功能属性。

        https://developer.work.weixin.qq.com/document/path/95513

        Args:
            **fields: GetBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。
                type: 必填。功能设置属性类型 1: 强制启用安全登录 2: IMAP/SMTP服务 3: POP/SMTP服务 4: 是否启用安全登录。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/useroption/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更改用户功能属性。

        须同时指定 type 和 value，或单独使用 option 批量更新。

        https://developer.work.weixin.qq.com/document/path/98008

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                option: 批量更新时使用的设置列表。须含 list。
                type: 要更新的功能属性类型，1 到 4。
                value: 设置值，1 启用，0 关闭。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/useroption/update",
            json=self._checked_body(
                UpdateBody,
                fields,
                one_of=("type", "option"),
                together=("type", "value"),
            ),
            result_processor=response_parser(StatusResponse),
        )
