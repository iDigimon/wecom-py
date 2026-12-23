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
            **fields: DownloadWeDriveFileBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 journal_uuid、file_id。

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
            **fields: GetRecordDetailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 journal_uuid。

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

        https://developer.work.weixin.qq.com/document/path/93393

        Args:
            **fields: GetRecordListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time、cursor、limit。

        Returns:
            GetRecordListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/journal/get_record_list",
            json=self._checked_body(GetRecordListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetRecordListResponse),
        )

    def get_stat_list(self, **fields: Unpack[GetStatListBody]) -> GetStatListResponse:
        """接口英文名：get_stat_list.

        该接口用于获取汇报统计数据。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93395

        Args:
            **fields: GetStatListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 template_id、start_time、end_time。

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
