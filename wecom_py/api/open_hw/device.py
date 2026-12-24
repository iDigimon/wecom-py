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

    def get_printer_job_download_url(
        self, **fields: Unpack[GetPrinterJobDownloadUrlBody]
    ) -> GetPrinterJobDownloadUrlResponse:
        """接口英文名：get_printer_job_download_url.

        该接口用于获取打印文件。

        https://developer.work.weixin.qq.com/document/path/96408

        Args:
            **fields: GetPrinterJobDownloadUrlBody 定义的关键字参数。
                job_id: 必填。下载任务的id，协议字段 jobid。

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
            **fields: GetPrinterJobListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_user_id: 必填。成员id，协议字段 open_userid。
                status: 任务状态： 0：获取未打印的任务； 1：获取打印成功的任务；2：获取打印失败的任务；不填则获取所有任务。
                cursor: 请求偏移量。
                limit: 本次请求任务数，不填默认为100，最大为200。
                begin_time: 打印任务起始时间。
                end_time: 打印任务结束时间。
                job_id_list: 任务id列表 ，最大支持传入200个jobid，协议字段 jobid_list。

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

    def push_scan_file(self, **fields: Unpack[PushScanFileBody]) -> StatusResponse:
        """接口英文名：push_scan_file.

        该接口用于上传扫描文件。

        https://developer.work.weixin.qq.com/document/path/96410

        Args:
            **fields: PushScanFileBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_user_id: 必填。用户id，协议字段 open_userid。
                file_name: 必填。文件名，协议字段 filename。
                auth_code: 必填。上传扫描文件auth_code 参见 auth_code字段。
                media_id: 上传扫描文件后取得的临时素材 ID。
                download_url: cdn下载链接，由厂商侧提供（如有），没有cdn能力的厂商可以使用mediaid，当传入download_url时，
                    接口会忽略mediaid字段。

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

    def report_printer_job_status(
        self, **fields: Unpack[ReportPrinterJobStatusBody]
    ) -> StatusResponse:
        """接口英文名：report_printer_job_status.

        该接口用于上报打印任务状态。

        status 为 1 时须提供 err_code 和 err_msg。

        https://developer.work.weixin.qq.com/document/path/96409

        Args:
            **fields: ReportPrinterJobStatusBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                job_id: 必填。下载任务的id，协议字段 jobid。
                status: 必填。打印结果，1 失败，2 成功。
                err_code: 打印失败时的错误码，status 为 1 时必填，协议字段 errcode。
                err_msg: UTF-8 编码的打印失败说明，status 为 1 时必填，协议字段 errmsg。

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

        status 为 2 时须提供 exception。

        https://developer.work.weixin.qq.com/document/path/96411

        Args:
            **fields: ReportPrinterStatusBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                status: 必填。1：打印机正常 2：打印机异常。
                exception: 异常描述，必须是utf8编码，当status为2时必填。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/openhw/device/report_printer_status",
            json=self._checked_body(
                ReportPrinterStatusBody,
                fields,
                any_of=("exception",) if fields.get("status") == 2 else (),
            ),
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

    def set_printer_job_trans_result(
        self, **fields: Unpack[SetPrinterJobTransResultBody]
    ) -> StatusResponse:
        """接口英文名：set_printer_job_trans_result.

        该接口用于返回转码后的打印文件。

        type 为 1 时须提供 page。

        https://developer.work.weixin.qq.com/document/path/96412

        Args:
            **fields: SetPrinterJobTransResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                job_id: 必填。转码任务id，协议字段 jobid。
                setting_version: 必填。预览转码设置列表 版本号，当用户更改打印配置选项时，version自增，
                    服务商只需要对接收到的最新version进行转码即可。
                page_size: 必填。转码后的 pdf总页数 / 图片总张数。
                type: 0: pdf , 1: jpg ，默认为0。
                page: 当前media_id / download_url 内容图片对应的页码，仅当type为 1时有效且参数必传，页码从1开始。
                media_id: 二进制对应的mediaid。
                download_url: cdn下载链接，由厂商侧提供（如有），没有cdn能力的厂商可以使用mediaid，当传入download_url时，
                    接口会忽略mediaid字段。
                err_code: 转码失败错误码，协议字段 errcode。
                err_msg: 转码失败错误描述，协议字段 errmsg。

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
