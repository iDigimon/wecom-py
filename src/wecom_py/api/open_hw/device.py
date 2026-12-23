"""企业微信 open_hw.device 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.open_hw.device import (
    GenIdDynamicQrCodeBody,
    GenIdDynamicQrCodeResponse,
    GenLoginQrCodeBody,
    GenLoginQrCodeResponse,
    GetDeviceDetailBody,
    GetDeviceDetailResponse,
    GetPrinterJobDownloadUrlBody,
    GetPrinterJobDownloadUrlResponse,
    GetPrinterJobListBody,
    GetPrinterJobListResponse,
    GetUserInfoByIdsBody,
    GetUserInfoByIdsResponse,
    GetUserInfoByPageBody,
    GetUserInfoByPageResponse,
    PushScanFileBody,
    ReportAccessDataBody,
    ReportAccessDataResponse,
    ReportBioInfoResultBody,
    ReportCheckInDataBody,
    ReportCheckInDataResponse,
    ReportDeviceStatusBody,
    ReportFirmwareUpgradeResultBody,
    ReportPrinterJobStatusBody,
    ReportPrinterStatusBody,
    ReportRemoteOpenResultBody,
    ReportTemperatureDataBody,
    ReportTemperatureDataResponse,
    SetPrinterJobTransResultBody,
)
from .. import WorkAPI


class DeviceAPI(WorkAPI):
    """企业微信 open_hw.device 资源."""

    def gen_id_dynamic_qr_code(
        self, **fields: Unpack[GenIdDynamicQrCodeBody]
    ) -> GenIdDynamicQrCodeResponse:
        """接口英文名：gen_id_dynamic_qrcode.

        该接口用于获取设备身份识别二维码。

        https://developer.work.weixin.qq.com/document/path/98024

        Args:
            **fields: GenIdDynamicQrCodeBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: GenLoginQrCodeBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: GetDeviceDetailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_sn。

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

    def get_printer_job_download_url(
        self, **fields: Unpack[GetPrinterJobDownloadUrlBody]
    ) -> GetPrinterJobDownloadUrlResponse:
        """接口英文名：get_printer_job_download_url.

        该接口用于获取打印文件。

        https://developer.work.weixin.qq.com/document/path/96408

        Args:
            **fields: GetPrinterJobDownloadUrlBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id。

        Returns:
            GetPrinterJobDownloadUrlResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/get_printer_job_download_url",
            json=self._checked_body(GetPrinterJobDownloadUrlBody, fields),
            credential="device",
            result_processor=self._downloads(
                response_parser(GetPrinterJobDownloadUrlResponse), "download_url"
            ),
        )

    def get_printer_job_list(
        self, **fields: Unpack[GetPrinterJobListBody]
    ) -> GetPrinterJobListResponse:
        """接口英文名：get_printer_job_list.

        该接口用于获取打印任务列表。

        https://developer.work.weixin.qq.com/document/path/96407

        Args:
            **fields: GetPrinterJobListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_user_id。

        Returns:
            GetPrinterJobListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/get_printer_job_list",
            json=self._checked_body(GetPrinterJobListBody, fields),
            credential="device",
            result_processor=response_parser(GetPrinterJobListResponse),
        )

    def get_user_info_by_ids(
        self, **fields: Unpack[GetUserInfoByIdsBody]
    ) -> GetUserInfoByIdsResponse:
        """接口英文名：get_userinfo_by_ids.

        该接口用于获取设备中指定成员的信息。

        https://developer.work.weixin.qq.com/document/path/96037

        Args:
            **fields: GetUserInfoByIdsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_item。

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
            **fields: GetUserInfoByPageBody 中的业务字段，嵌套对象使用协议字段名。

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

    def push_scan_file(self, **fields: Unpack[PushScanFileBody]) -> StatusResponse:
        """接口英文名：push_scan_file.

        该接口用于上传扫描文件。

        https://developer.work.weixin.qq.com/document/path/96410

        Args:
            **fields: PushScanFileBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_user_id、file_name、auth_code。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/push_scan_file",
            json=self._checked_body(PushScanFileBody, fields),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    def report_access_data(
        self, **fields: Unpack[ReportAccessDataBody]
    ) -> ReportAccessDataResponse:
        """接口英文名：report_access_data.

        该接口用于上报门禁通行记录。

        https://developer.work.weixin.qq.com/document/path/95997

        Args:
            **fields: ReportAccessDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 access_data。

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
            **fields: ReportBioInfoResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 err_code。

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
            **fields: ReportCheckInDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 check_in_data。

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
            **fields: ReportDeviceStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 online_status、cur_version。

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
            **fields: ReportFirmwareUpgradeResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 oper_id、cur_version、err_code。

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

    def report_printer_job_status(
        self, **fields: Unpack[ReportPrinterJobStatusBody]
    ) -> StatusResponse:
        """接口英文名：report_printer_job_status.

        该接口用于上报打印任务状态。

        status 为 1 时须提供 err_code 和 err_msg。

        https://developer.work.weixin.qq.com/document/path/96409

        Args:
            **fields: ReportPrinterJobStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id、status。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_printer_job_status",
            json=self._checked_body(
                ReportPrinterJobStatusBody,
                fields,
                required=("err_code", "err_msg") if fields.get("status") == 1 else (),
            ),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )

    def report_printer_status(
        self, **fields: Unpack[ReportPrinterStatusBody]
    ) -> StatusResponse:
        """接口英文名：report_printer_status.

        该接口用于上报打印机状态变更。

        https://developer.work.weixin.qq.com/document/path/96411

        Args:
            **fields: ReportPrinterStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 status。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_printer_status",
            json=self._checked_body(ReportPrinterStatusBody, fields),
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
            **fields: ReportRemoteOpenResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 oper_id、type、err_code。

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
            **fields: ReportTemperatureDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 temperature_data。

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

    def set_printer_job_trans_result(
        self, **fields: Unpack[SetPrinterJobTransResultBody]
    ) -> StatusResponse:
        """接口英文名：set_printer_job_trans_result.

        该接口用于返回转码后的打印文件。

        type 为 1 时须提供 page。

        https://developer.work.weixin.qq.com/document/path/96412

        Args:
            **fields: SetPrinterJobTransResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id、setting_version、page_size。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/set_printer_job_trans_result",
            json=self._checked_body(
                SetPrinterJobTransResultBody,
                fields,
                required=("page",) if fields.get("type") == 1 else (),
            ),
            credential="device",
            result_processor=response_parser(StatusResponse),
        )
