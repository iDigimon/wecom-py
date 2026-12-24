"""打印机、扫描文件与打印任务接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.open_hw.printer import (
    GetPrinterJobDownloadUrlBody,
    GetPrinterJobDownloadUrlResponse,
    GetPrinterJobListBody,
    GetPrinterJobListResponse,
    PushScanFileBody,
    ReportPrinterJobStatusBody,
    ReportPrinterStatusBody,
    SetPrinterJobTransResultBody,
)
from .. import WorkAPI


class PrinterAPI(WorkAPI):
    """管理打印机、扫描文件与打印任务."""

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
