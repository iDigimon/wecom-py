"""企业微信 open_hw.open_hw 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.credentials import (
    DeviceTokenResponse,
    ModelTokenResponse,
)
from ...models.open_hw.open_hw import (
    GetDeviceSecretBody,
    GetDeviceSecretResponse,
)
from .. import WorkAPI


class OpenHwAPI(WorkAPI):
    """企业微信 open_hw.open_hw 资源."""

    def get_device_secret(
        self, **fields: Unpack[GetDeviceSecretBody]
    ) -> GetDeviceSecretResponse:
        """接口英文名：get_device_secret.

        该接口用于获取设备授权密钥。

        https://developer.work.weixin.qq.com/document/path/95993

        Args:
            **fields: GetDeviceSecretBody 定义的关键字参数。
                auth_code: 必填。企业绑定设备时，企业微信回调的授权code，长度为64至512个字节。 仅支持消费一次。

        Returns:
            GetDeviceSecretResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/get_device_secret",
            json=self._checked_body(GetDeviceSecretBody, fields),
            credential="model",
            result_processor=response_parser(GetDeviceSecretResponse),
        )

    def get_device_token(self) -> DeviceTokenResponse:
        """接口英文名：get_device_token.

        该接口用于获取设备调用凭证。

        https://developer.work.weixin.qq.com/document/path/96022

        Returns:
            DeviceTokenResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        client = self.client._require_role("hardware")
        return self._request(
            "POST",
            "/cgi-bin/openhw/get_device_token",
            json=client._device_credentials(),
            credential="model",
            result_processor=response_parser(DeviceTokenResponse),
        )

    def get_model_token(self) -> ModelTokenResponse:
        """接口英文名：get_model_token.

        该接口用于获取设备型号调用凭证。

        https://developer.work.weixin.qq.com/document/path/95992

        Returns:
            ModelTokenResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        client = self.client._require_role("hardware")
        return self._request(
            "POST",
            "/cgi-bin/openhw/get_model_token",
            json=client._model_credentials(),
            credential=None,
            result_processor=response_parser(ModelTokenResponse),
        )
