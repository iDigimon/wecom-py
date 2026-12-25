"""设备凭据、成员与状态上报接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.credentials import DeviceTokenResponse
from ...models.open_hw.device import (
    GenIdDynamicQrCodeBody,
    GenIdDynamicQrCodeResponse,
    GenLoginQrCodeBody,
    GenLoginQrCodeResponse,
    GetDeviceDetailBody,
    GetDeviceDetailResponse,
    GetDeviceSecretBody,
    GetDeviceSecretResponse,
    GetUserInfoByIdsBody,
    GetUserInfoByIdsResponse,
    GetUserInfoByPageBody,
    GetUserInfoByPageResponse,
    ReportAccessDataBody,
    ReportAccessDataResponse,
    ReportBioInfoResultBody,
    ReportCheckInDataBody,
    ReportCheckInDataResponse,
    ReportDeviceStatusBody,
    ReportFirmwareUpgradeResultBody,
    ReportRemoteOpenResultBody,
    ReportTemperatureDataBody,
    ReportTemperatureDataResponse,
)
from .. import WorkAPI


class DeviceAPI(WorkAPI):
    """获取设备凭据、查询成员并上报设备状态."""

    def gen_id_dynamic_qr_code(
        self, **fields: Unpack[GenIdDynamicQrCodeBody]
    ) -> GenIdDynamicQrCodeResponse:
        """接口英文名：gen_id_dynamic_qrcode.

        该接口用于获取设备身份识别二维码。

        https://developer.work.weixin.qq.com/document/path/98024

        Args:
            **fields: GenIdDynamicQrCodeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                device_sn: 设备sn编码。
                state: 扫码后下发透传给设备的state值。

        Returns:
            GenIdDynamicQrCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/gen_id_dynamic_qrcode",
            json=wire_body(GenIdDynamicQrCodeBody, fields),
            credential="model",
            result_processor=response_parser(GenIdDynamicQrCodeResponse),
        )

    def gen_login_qr_code(
        self, **fields: Unpack[GenLoginQrCodeBody]
    ) -> GenLoginQrCodeResponse:
        """接口英文名：gen_login_qrcode.

        该接口用于获取设备管理二维码。

        https://developer.work.weixin.qq.com/document/path/98023

        Args:
            **fields: GenLoginQrCodeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                state: 扫码后下发透传给设备的state值。
                type: 二维码类型，0 静态二维码 1 动态二维码。

        Returns:
            GenLoginQrCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/gen_login_qrcode",
            json=wire_body(GenLoginQrCodeBody, fields),
            credential="device",
            result_processor=response_parser(GenLoginQrCodeResponse),
        )

    def get_device_detail(
        self, **fields: Unpack[GetDeviceDetailBody]
    ) -> GetDeviceDetailResponse:
        """接口英文名：get_device_detail.

        该接口用于获取设备详情。

        https://developer.work.weixin.qq.com/document/path/95982

        Args:
            **fields: GetDeviceDetailBody 定义的关键字参数。
                device_sn: 必填。设备SN。

        Returns:
            GetDeviceDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/get_device_detail",
            json=self._checked_body(GetDeviceDetailBody, fields),
            credential="model",
            result_processor=response_parser(GetDeviceDetailResponse),
        )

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
            dedicated=True,
            identities=("device",),
            json=client._device_credentials(),
            credential="model",
            result_processor=response_parser(DeviceTokenResponse),
        )

    def get_user_info_by_ids(
        self, **fields: Unpack[GetUserInfoByIdsBody]
    ) -> GetUserInfoByIdsResponse:
        """接口英文名：get_userinfo_by_ids.

        该接口用于获取设备中指定成员的信息。

        https://developer.work.weixin.qq.com/document/path/96037

        Args:
            **fields: GetUserInfoByIdsBody 定义的关键字参数。
                user_item: 必填。获取成员的id列表，最多100条。每项须含 open_userid、user_type。

        Returns:
            GetUserInfoByIdsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/get_userinfo_by_ids",
            json=self._checked_body(GetUserInfoByIdsBody, fields),
            credential="device",
            result_processor=response_parser(GetUserInfoByIdsResponse),
        )

    def get_user_info_by_page(
        self, **fields: Unpack[GetUserInfoByPageBody]
    ) -> GetUserInfoByPageResponse:
        """接口英文名：get_userinfo_by_page.

        该接口用于全量获取设备成员列表。

        https://developer.work.weixin.qq.com/document/path/95984

        Args:
            **fields: GetUserInfoByPageBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 上一次调用时返回的next_cursor，初次调用可以不填。
                limit: 返回的最大记录数，整型，最大值200，默认值100。
                only_perm_version: 是否仅获取perm_version，若为true，会忽略输入的其他参数。

        Returns:
            GetUserInfoByPageResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/get_userinfo_by_page",
            json=wire_body(GetUserInfoByPageBody, fields),
            credential="device",
            result_processor=response_parser(GetUserInfoByPageResponse),
        )

    def report_access_data(
        self, **fields: Unpack[ReportAccessDataBody]
    ) -> ReportAccessDataResponse:
        """接口英文名：report_access_data.

        该接口用于上报门禁通行记录。

        https://developer.work.weixin.qq.com/document/path/95997

        Args:
            **fields: ReportAccessDataBody 定义的关键字参数。
                access_data: 必填。门禁数据，最多批量上报100条数据。每项须含 open_userid、user_type、timestamp。

        Returns:
            ReportAccessDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_access_data",
            json=self._checked_body(ReportAccessDataBody, fields),
            credential="device",
            result_processor=response_parser(ReportAccessDataResponse),
        )

    def report_bio_info_result(
        self, **fields: Unpack[ReportBioInfoResultBody]
    ) -> StatusResponse:
        """接口英文名：report_bio_info_result.

        该接口用于上报成员识别信息变化结果。

        https://developer.work.weixin.qq.com/document/path/96000

        Args:
            **fields: ReportBioInfoResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                err_code: 必填。识别信息录入事件的操作结果：0-录入成功；1-设备离线；其他失败-厂商自定义，协议字段 errcode。
                oper_id: 设备操作标识。
                open_user_id: 录入成员的open_userid，oper_id不存在或者为空时生效，协议字段 open_userid。
                user_type: 成员类型，0 企业成员，2 家校学生，oper_id不存在或者为空时生效。
                bio_info_type: 上报生物信息结果类型，1 指纹，2 人脸，oper_id不存在或者为空时生效。
                err_msg: 识别信息录入事件的操作结果描述，如：设备离线，找不到人脸等，协议字段 errmsg。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_bio_info_result",
            json=self._checked_body(ReportBioInfoResultBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    def report_check_in_data(
        self, **fields: Unpack[ReportCheckInDataBody]
    ) -> ReportCheckInDataResponse:
        """接口英文名：report_checkin_data.

        该接口用于上报考勤打卡记录。

        https://developer.work.weixin.qq.com/document/path/95985

        Args:
            **fields: ReportCheckInDataBody 定义的关键字参数。
                check_in_data: 必填。打卡数据，最多批量上报100条数据，协议字段 checkin_data。
                    每项须含 open_userid、user_type、timestamp。

        Returns:
            ReportCheckInDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_checkin_data",
            json=self._checked_body(ReportCheckInDataBody, fields),
            credential="device",
            result_processor=response_parser(ReportCheckInDataResponse),
        )

    def report_device_status(
        self, **fields: Unpack[ReportDeviceStatusBody]
    ) -> StatusResponse:
        """接口英文名：report_device_status.

        该接口用于更新设备状态。

        https://developer.work.weixin.qq.com/document/path/95983

        Args:
            **fields: ReportDeviceStatusBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                online_status: 必填。设备在线状态：1-在线，2-离线。
                cur_version: 必填。设备当前固件版本，最长32字节。
                upgradable_version: 当前设备可升级的固件版本，最长32字节。
                upgradable_version_desc: 当前设备可升级固件信息的简要描述，最长256字节。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_device_status",
            json=self._checked_body(ReportDeviceStatusBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    def report_firmware_upgrade_result(
        self, **fields: Unpack[ReportFirmwareUpgradeResultBody]
    ) -> StatusResponse:
        """接口英文名：report_firmware_upgrade_result.

        该接口用于上报设备固件升级结果。

        https://developer.work.weixin.qq.com/document/path/95999

        Args:
            **fields: ReportFirmwareUpgradeResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                oper_id: 必填。固件升级事件中携带的操作id。
                cur_version: 必填。设备当前固件版本。
                err_code: 必填。固件升级结果，0-升级成功，1-设备离线，其他失败-厂商自定义，协议字段 errcode。
                err_msg: 固件升级结果描述，升级失败时请简短描述失败原因，协议字段 errmsg。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_firmware_upgrade_result",
            json=self._checked_body(ReportFirmwareUpgradeResultBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    def report_remote_open_result(
        self, **fields: Unpack[ReportRemoteOpenResultBody]
    ) -> StatusResponse:
        """接口英文名：report_remote_open_result.

        该接口用于上报远程开门结果。

        https://developer.work.weixin.qq.com/document/path/96048

        Args:
            **fields: ReportRemoteOpenResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                oper_id: 必填。远程开门指令的操作id，用户发起远程开门操作后，企业微信给厂商的回调中会携带操作id。
                type: 必填。上报类型 remote_open_door 门禁app点击远程开门，scan_qrcode_open 扫码门禁开门。
                err_code: 必填。远程开门事件的操作结果：门禁远程开门指令执行结果，0：成功， 1：失败，协议字段 errcode。
                err_msg: 远程开门事件的操作结果描述，如：设备离线等，协议字段 errmsg。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_remote_open_result",
            json=self._checked_body(ReportRemoteOpenResultBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    def report_temperature_data(
        self, **fields: Unpack[ReportTemperatureDataBody]
    ) -> ReportTemperatureDataResponse:
        """接口英文名：report_temperature_data.

        该接口用于上报体温检测记录。

        https://developer.work.weixin.qq.com/document/path/95986

        Args:
            **fields: ReportTemperatureDataBody 定义的关键字参数。
                temperature_data: 必填。温度数据，最多批量上报100条。
                    每项须含 open_userid、user_type、temperature、timestamp、status。

        Returns:
            ReportTemperatureDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_temperature_data",
            json=self._checked_body(ReportTemperatureDataBody, fields),
            credential="device",
            result_processor=response_parser(ReportTemperatureDataResponse),
        )
