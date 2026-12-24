"""服务商设备与绑定信息接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.service.device import (
    AddDeviceBody,
    AddDeviceResponse,
    DelDeviceBody,
    FetchDeviceLogBody,
    GetDeviceAuthInfoBody,
    GetDeviceAuthInfoResponse,
    ListDeviceBody,
    ListDeviceResponse,
    ResetSecretNoBody,
    SetPrinterSupportStateBody,
)
from .. import WorkAPI


class DeviceAPI(WorkAPI):
    """管理服务商设备与绑定信息."""

    def add_device(self, **fields: Unpack[AddDeviceBody]) -> AddDeviceResponse:
        """接口英文名：add_device.

        该接口用于添加设备实例。

        https://developer.work.weixin.qq.com/document/path/90626

        Args:
            **fields: AddDeviceBody 定义的关键字参数。
                model_id: 必填。设备的型号id，在服务商管理端添加设备型号之后，可以查看型号id。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同。

        Returns:
            AddDeviceResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/add_device",
            json=self._checked_body(AddDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(AddDeviceResponse),
        )

    def del_device(self, **fields: Unpack[DelDeviceBody]) -> StatusResponse:
        """接口英文名：del_device.

        该接口用于删除设备实例。

        https://developer.work.weixin.qq.com/document/path/92770

        Args:
            **fields: DelDeviceBody 定义的关键字参数。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/del_device",
            json=self._checked_body(DelDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def fetch_device_log(self, **fields: Unpack[FetchDeviceLogBody]) -> StatusResponse:
        """接口英文名：fetch_device_log.

        该接口用于上传设备日志。

        https://developer.work.weixin.qq.com/document/path/91475

        Args:
            **fields: FetchDeviceLogBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节。
                hint: 提示参数，企业微信后台会将此参数透传给设备，设备可根据此参数来决定要上传哪部分日志，服务商可根据实际业务需求来使用此参数，
                    最长为128字节。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/fetch_device_log",
            json=self._checked_body(FetchDeviceLogBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def get_device_auth_info(
        self, **fields: Unpack[GetDeviceAuthInfoBody]
    ) -> GetDeviceAuthInfoResponse:
        """接口英文名：get_device_auth_info.

        该接口用于查询设备绑定信息。

        https://developer.work.weixin.qq.com/document/path/90753

        Args:
            **fields: GetDeviceAuthInfoBody 定义的关键字参数。
                device_sn: 必填。硬件序列号。

        Returns:
            GetDeviceAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_device_auth_info",
            json=self._checked_body(GetDeviceAuthInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetDeviceAuthInfoResponse),
        )

    def list_device(self, **fields: Unpack[ListDeviceBody]) -> ListDeviceResponse:
        """接口英文名：list_device.

        该接口用于获取设备列表。

        https://developer.work.weixin.qq.com/document/path/91346

        Args:
            **fields: ListDeviceBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                offset: 用于分页拉取数据，表示偏移量。
                limit: 用于分页拉取数据，表示请求的数据条数。

        Returns:
            ListDeviceResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/list_device",
            json=wire_body(ListDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(ListDeviceResponse),
        )

    def reset_secret_no(self, **fields: Unpack[ResetSecretNoBody]) -> StatusResponse:
        """接口英文名：reset_secret_no.

        该接口用于重置设备SecretNo。

        https://developer.work.weixin.qq.com/document/path/90631

        Args:
            **fields: ResetSecretNoBody 定义的关键字参数。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/reset_secret_no",
            json=self._checked_body(ResetSecretNoBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def set_printer_support_state(
        self, **fields: Unpack[SetPrinterSupportStateBody]
    ) -> StatusResponse:
        """接口英文名：set_printer_support_state.

        该接口用于设置打印机支持状态。

        https://developer.work.weixin.qq.com/document/path/92782

        Args:
            **fields: SetPrinterSupportStateBody 定义的关键字参数。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同。
                not_supported_printer: 必填。是否支持打印机，1：不支持，0：支持。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/set_printer_support_state",
            json=self._checked_body(SetPrinterSupportStateBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )
