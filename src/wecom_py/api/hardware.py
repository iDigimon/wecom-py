"""企业微信 hardware 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.responses import response_parser
from ..models.hardware import (
    GetDeviceFeatureBody,
    GetDeviceFeatureResponse,
    GetHardwareCheckInDataBody,
    GetHardwareCheckInDataResponse,
)
from . import WorkAPI


class HardwareAPI(WorkAPI):
    """企业微信 hardware 资源."""

    def get_device_feature(
        self, **fields: Unpack[GetDeviceFeatureBody]
    ) -> GetDeviceFeatureResponse:
        """接口英文名：get_device_feature.

        该接口用于获取设备自定义参数。

        https://developer.work.weixin.qq.com/document/path/92739

        Args:
            **fields: GetDeviceFeatureBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetDeviceFeatureResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/hardware/get_device_feature",
            json=wire_body(GetDeviceFeatureBody, fields),
            credential="provider",
            result_processor=response_parser(GetDeviceFeatureResponse),
        )

    def get_hardware_check_in_data(
        self, **fields: Unpack[GetHardwareCheckInDataBody]
    ) -> GetHardwareCheckInDataResponse:
        """接口英文名：get_hardware_checkin_data.

        该接口用于获取设备打卡数据。

        代开发应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94126

        Args:
            **fields: GetHardwareCheckInDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time、user_id_list。

        Returns:
            GetHardwareCheckInDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/hardware/get_hardware_checkin_data",
            json=self._checked_body(GetHardwareCheckInDataBody, fields),
            unsupported=("customized",),
            result_processor=response_parser(GetHardwareCheckInDataResponse),
        )
