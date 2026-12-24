"""企业微信 oa.journal 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.oa.journal import (
    DownloadWeDriveFileBody,
    DownloadWeDriveFileResponse,
    GetRecordDetailBody,
    GetRecordDetailResponse,
    GetRecordListBody,
    GetRecordListResponse,
    GetStatListBody,
    GetStatListResponse,
)
from .. import WorkAPI


class JournalAPI(WorkAPI):
    """企业微信 oa.journal 资源."""

    def download_we_drive_file(
        self, **fields: Unpack[DownloadWeDriveFileBody]
    ) -> DownloadWeDriveFileResponse:
        """接口英文名：download_wedrive_file.

        该接口用于下载微盘文件。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98021

        Args:
            **fields: DownloadWeDriveFileBody 定义的关键字参数。
                journal_uuid: 必填。汇报记录id，协议字段 journaluuid。
                file_id: 必填。微盘fileid。返回的微盘附件fileid。
                    必须是journaluuid对应的汇报关联的wedrive_files，协议字段 fileid。

        Returns:
            DownloadWeDriveFileResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/journal/download_wedrive_file",
            json=self._checked_body(DownloadWeDriveFileBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=self._downloads(
                response_parser(DownloadWeDriveFileResponse), "download_url"
            ),
        )

    def get_record_detail(
        self, **fields: Unpack[GetRecordDetailBody]
    ) -> GetRecordDetailResponse:
        """接口英文名：get_record_detail.

        该接口用于获取汇报记录详情。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93394

        Args:
            **fields: GetRecordDetailBody 定义的关键字参数。
                journal_uuid: 必填。-不多于256字节，协议字段 journaluuid。

        Returns:
            GetRecordDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/journal/get_record_detail",
            json=self._checked_body(GetRecordDetailBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetRecordDetailResponse),
        )

    def get_record_list(
        self, **fields: Unpack[GetRecordListBody]
    ) -> GetRecordListResponse:
        """接口英文名：get_record_list.

        该接口用于批量获取汇报记录单号。

        代开发应用、第三方应用暂不支持此接口。

        查询跨度不能超过一个月（按 31 天上限校验）。

        https://developer.work.weixin.qq.com/document/path/93393

        Args:
            **fields: GetRecordListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。开始时间，协议字段 starttime。
                end_time: 必填。结束时间,开始时间和结束时间间隔不能超过一个月，协议字段 endtime。
                cursor: 必填。游标首次请求传0，非首次请求携带上一次请求返回的next_cursor。
                limit: 必填。拉取条数。
                filters: 过滤条件。每项须含 key、value。

        Returns:
            GetRecordListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/journal/get_record_list",
            json=self._checked_body(
                GetRecordListBody,
                fields,
                max_days=31,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetRecordListResponse),
        )

    def get_stat_list(self, **fields: Unpack[GetStatListBody]) -> GetStatListResponse:
        """接口英文名：get_stat_list.

        该接口用于获取汇报统计数据。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93395

        Args:
            **fields: GetStatListBody 定义的关键字参数。
                template_id: 必填。汇报表单id,不多于256字节。
                start_time: 必填。开始时间，协议字段 starttime。
                end_time: 必填。结束时间，时间区间最大长度为一年，协议字段 endtime。

        Returns:
            GetStatListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/journal/get_stat_list",
            json=self._checked_body(GetStatListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetStatListResponse),
        )
