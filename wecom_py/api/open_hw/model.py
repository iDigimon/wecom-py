"""企业微信 open_hw.model 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.open_hw.model import (
    RegisterSnBody,
    RegisterSnResponse,
    UnregisterSnBody,
)
from .. import WorkAPI


class ModelAPI(WorkAPI):
    """企业微信 open_hw.model 资源."""

    def register_sn(self, **fields: Unpack[RegisterSnBody]) -> RegisterSnResponse:
        """接口英文名：register_sn.

        该接口用于录入设备。

        https://developer.work.weixin.qq.com/document/path/95980

        Args:
            **fields: RegisterSnBody 定义的关键字参数。
                device_sn: 必填。设备SN（全局唯一）。

        Returns:
            RegisterSnResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/model/register_sn",
            json=self._checked_body(RegisterSnBody, fields),
            credential="model",
            result_processor=response_parser(RegisterSnResponse),
        )

    def unregister_sn(self, **fields: Unpack[UnregisterSnBody]) -> StatusResponse:
        """接口英文名：unregister_sn.

        该接口用于删除设备。

        https://developer.work.weixin.qq.com/document/path/95981

        Args:
            **fields: UnregisterSnBody 定义的关键字参数。
                device_sn: 必填。设备SN。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/model/unregister_sn",
            json=self._checked_body(UnregisterSnBody, fields),
            credential="model",
            result_processor=response_parser(StatusResponse),
        )
