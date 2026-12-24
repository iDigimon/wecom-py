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
            **fields: DeleteBody 定义的关键字参数。
                meeting_record_id: 必填。会议录制ID。
                meeting_id: 必填。会议ID，协议字段 meetingid。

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
            **fields: DeleteFileBody 定义的关键字参数。
                record_file_id: 必填。录制文件ID。
                meeting_id: 必填。会议D，协议字段 meetingid。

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
            **fields: GetFileBody 定义的关键字参数。
                record_file_id: 必填。会议录制ID。
                meeting_id: 必填。会议ID，协议字段 meetingid。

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
            **fields: GetFileListBody 定义的关键字参数。
                meeting_record_id: 必填。会议录制ID。
                meeting_id: 必填。会议ID，协议字段 meetingid。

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

        查询跨度不能超过31天。

        https://developer.work.weixin.qq.com/document/path/98209

        Args:
            **fields: GetStatisticsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_record_id: 必填。会议录制ID。
                meeting_id: 会议标识，协议字段 meetingid。
                start_time: 查询起始时间戳，UNIX 时间戳（单位秒）。说明：默认展示最近31天的数据，时间区间不允许超过31天。
                end_time: 查询结束时间戳，UNIX 时间戳（单位秒）。说明：默认展示最近31天的数据，时间区间不允许超过31天。

        Returns:
            GetStatisticsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/get_statistics",
            json=self._checked_body(
                GetStatisticsBody,
                fields,
                max_days=31,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetStatisticsResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取会议录制列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        查询跨度不能超过31天。meeting_id、meeting_code 和 user_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/98192

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。查询起始时间戳，UNIX 时间戳（单位秒）。说明：查询时间区间跨度不允许超过31天。
                end_time: 必填。查询结束时间戳，UNIX 时间戳（单位秒）。说明：查询时间区间跨度不允许超过31天。
                meeting_id: 会议 ID，不为空时优先根据会议 ID 查询，协议字段 meetingid。
                meeting_code: 会议 code。
                user_id: 成员标识，协议字段 userid。
                cursor: 上一次调用时返回的next_cursor，初次调用可不传。
                limit: 单次查询返回的最大数量限制，默认为10，最大20。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/list",
            json=self._checked_body(
                ListBody,
                fields,
                max_days=31,
                any_of=("meeting_id", "meeting_code", "user_id"),
            ),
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
            **fields: UpdateSharingConfigBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_record_id: 必填。会议录制ID。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                sharing_config: 共享配置。
                    可传 enable_sharing、sharing_auth_type、enable_password 等。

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
