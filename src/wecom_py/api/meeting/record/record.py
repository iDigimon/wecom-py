"""企业微信 meeting.record.record 接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ....models.meeting.record.record import (
    DeleteBody,
    DeleteFileBody,
    GetFileBody,
    GetFileListBody,
    GetFileListResponse,
    GetFileResponse,
    GetStatisticsBody,
    GetStatisticsResponse,
    ListBody,
    ListResponse,
    UpdateSharingConfigBody,
)
from ... import WorkAPI


class RecordAPI(WorkAPI):
    """企业微信 meeting.record.record 资源."""

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除会议录制。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98206

        Args:
            **fields: DeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_record_id、meeting_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/delete",
            json=self._checked_body(DeleteBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def delete_file(self, **fields: Unpack[DeleteFileBody]) -> StatusResponse:
        """接口英文名：delete_file.

        该接口用于删除单个录制文件。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98207

        Args:
            **fields: DeleteFileBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 record_file_id、meeting_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/delete_file",
            json=self._checked_body(DeleteFileBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def get_file(self, **fields: Unpack[GetFileBody]) -> GetFileResponse:
        """接口英文名：get_file.

        该接口用于获取单个录制文件详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98205

        Args:
            **fields: GetFileBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 record_file_id、meeting_id。

        Returns:
            GetFileResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/get_file",
            json=self._checked_body(GetFileBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=self._downloads(
                response_parser(GetFileResponse), "audio_address", "download_address"
            ),
        )

    def get_file_list(self, **fields: Unpack[GetFileListBody]) -> GetFileListResponse:
        """接口英文名：get_file_list.

        该接口用于获取会议录制地址。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98196

        Args:
            **fields: GetFileListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_record_id、meeting_id。

        Returns:
            GetFileListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/get_file_list",
            json=self._checked_body(GetFileListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=self._downloads(
                response_parser(GetFileListResponse),
                "audio_address",
                "download_address",
            ),
        )

    def get_statistics(
        self, **fields: Unpack[GetStatisticsBody]
    ) -> GetStatisticsResponse:
        """接口英文名：get_statistics.

        该接口用于获取录制文件访问统计。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98209

        Args:
            **fields: GetStatisticsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_record_id。

        Returns:
            GetStatisticsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/get_statistics",
            json=self._checked_body(GetStatisticsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetStatisticsResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取会议录制列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98192

        Args:
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/list",
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    def update_sharing_config(
        self, **fields: Unpack[UpdateSharingConfigBody]
    ) -> StatusResponse:
        """接口英文名：update_sharing_config.

        该接口用于修改会议录制共享设置。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98208

        Args:
            **fields: UpdateSharingConfigBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_record_id、meeting_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/update_sharing_config",
            json=self._checked_body(UpdateSharingConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
