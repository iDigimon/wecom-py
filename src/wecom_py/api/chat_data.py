"""企业微信 chat_data 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import JSONValue, StatusResponse, validate_json_object
from ..core.request import renamed_keywords, validate_request
from ..core.responses import response_parser
from ..models.chat_data import (
    AsyncProgramResultBody,
    AsyncProgramResultResponse,
    AsyncProgramTaskBody,
    AsyncProgramTaskResponse,
    CheckDebugModeBody,
    CheckDebugModeResponse,
    CloseDebugModeBody,
    GetAuthUserListBody,
    GetAuthUserListResponse,
    GetCorpAuthInfoResponse,
    GetHideSensitiveInfoConfigBody,
    GetHideSensitiveInfoConfigResponse,
    GetLogLevelBody,
    GetLogLevelResponse,
    OpenDebugModeBody,
    SetHideSensitiveInfoConfigBody,
    SetLogLevelBody,
    SetPublicKeyBody,
    SetReceiveCallbackBody,
    SyncCallProgramBody,
    SyncCallProgramResponse,
)
from ..models.multipart import MediaUploadResponse
from ..models.query import MediaTypeParams
from . import Upload, WorkAPI


class ChatDataAPI(WorkAPI):
    """企业微信 chat_data 资源."""

    def async_program_result(
        self, **fields: Unpack[AsyncProgramResultBody]
    ) -> AsyncProgramResultResponse:
        """接口英文名：async_program_result.

        该接口用于获取专区程序任务结果。

        https://developer.work.weixin.qq.com/document/path/99966

        Args:
            **fields: AsyncProgramResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id。

        Returns:
            AsyncProgramResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/async_program_result",
            json=self._checked_body(AsyncProgramResultBody, fields),
            result_processor=response_parser(AsyncProgramResultResponse),
        )

    def async_program_task(
        self, **fields: Unpack[AsyncProgramTaskBody]
    ) -> AsyncProgramTaskResponse:
        """接口英文名：async_program_task.

        该接口用于创建专区程序调用任务。

        https://developer.work.weixin.qq.com/document/path/99966

        Args:
            **fields: AsyncProgramTaskBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 program_id、ability_id、request_data。

        Returns:
            AsyncProgramTaskResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/async_program_task",
            json=self._checked_body(AsyncProgramTaskBody, fields),
            result_processor=response_parser(AsyncProgramTaskResponse),
        )

    def check_debug_mode(
        self, **fields: Unpack[CheckDebugModeBody]
    ) -> CheckDebugModeResponse:
        """接口英文名：check_debug_mode.

        该接口用于获取专区调试模式状态。

        https://developer.work.weixin.qq.com/document/path/100113

        Args:
            **fields: CheckDebugModeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 program_id。

        Returns:
            CheckDebugModeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/check_debug_mode",
            json=self._checked_body(CheckDebugModeBody, fields),
            result_processor=response_parser(CheckDebugModeResponse),
        )

    def close_debug_mode(self, **fields: Unpack[CloseDebugModeBody]) -> StatusResponse:
        """接口英文名：close_debug_mode.

        该接口用于关闭专区调试模式。

        https://developer.work.weixin.qq.com/document/path/100088

        Args:
            **fields: CloseDebugModeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 program_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/close_debug_mode",
            json=self._checked_body(CloseDebugModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_auth_user_list(
        self, **fields: Unpack[GetAuthUserListBody]
    ) -> GetAuthUserListResponse:
        """接口英文名：get_auth_user_list.

        该接口用于获取会话存档授权成员列表。

        https://developer.work.weixin.qq.com/document/path/99962

        Args:
            **fields: GetAuthUserListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetAuthUserListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/get_auth_user_list",
            json=wire_body(GetAuthUserListBody, fields),
            result_processor=response_parser(GetAuthUserListResponse),
        )

    def get_corp_auth_info(self, **fields: JSONValue) -> GetCorpAuthInfoResponse:
        """接口英文名：get_corp_auth_info.

        该接口用于获取数据与智能专区授权信息。

        自建应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/100244

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            GetCorpAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/get_corp_auth_info",
            json=validate_json_object(fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetCorpAuthInfoResponse),
        )

    def get_hide_sensitive_info_config(
        self, **fields: Unpack[GetHideSensitiveInfoConfigBody]
    ) -> GetHideSensitiveInfoConfigResponse:
        """接口英文名：get_hide_sensitiveinfo_config.

        该接口用于获取成员会话组件敏感信息隐藏配置。

        https://developer.work.weixin.qq.com/document/path/100139

        Args:
            **fields: GetHideSensitiveInfoConfigBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id。

        Returns:
            GetHideSensitiveInfoConfigResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/get_hide_sensitiveinfo_config",
            json=self._checked_body(GetHideSensitiveInfoConfigBody, fields),
            result_processor=response_parser(GetHideSensitiveInfoConfigResponse),
        )

    def get_log_level(self, **fields: Unpack[GetLogLevelBody]) -> GetLogLevelResponse:
        """接口英文名：get_log_level.

        该接口用于获取当前日志打印级别。

        https://developer.work.weixin.qq.com/document/path/100108

        Args:
            **fields: GetLogLevelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 program_id。

        Returns:
            GetLogLevelResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/get_log_level",
            json=self._checked_body(GetLogLevelBody, fields),
            result_processor=response_parser(GetLogLevelResponse),
        )

    def open_debug_mode(self, **fields: Unpack[OpenDebugModeBody]) -> StatusResponse:
        """接口英文名：open_debug_mode.

        该接口用于开启专区调试模式。

        https://developer.work.weixin.qq.com/document/path/100087

        Args:
            **fields: OpenDebugModeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 program_id、debug_token。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/open_debug_mode",
            json=self._checked_body(OpenDebugModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_hide_sensitive_info_config(
        self, **fields: Unpack[SetHideSensitiveInfoConfigBody]
    ) -> StatusResponse:
        """接口英文名：set_hide_sensitiveinfo_config.

        该接口用于设置成员会话组件敏感信息隐藏配置。

        https://developer.work.weixin.qq.com/document/path/100139

        Args:
            **fields: SetHideSensitiveInfoConfigBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、config。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/set_hide_sensitiveinfo_config",
            json=self._checked_body(SetHideSensitiveInfoConfigBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_log_level(self, **fields: Unpack[SetLogLevelBody]) -> StatusResponse:
        """接口英文名：set_log_level.

        该接口用于设置日志打印级别。

        https://developer.work.weixin.qq.com/document/path/100108

        Args:
            **fields: SetLogLevelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 program_id、log_level。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/set_log_level",
            json=self._checked_body(SetLogLevelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_public_key(self, **fields: Unpack[SetPublicKeyBody]) -> StatusResponse:
        """接口英文名：set_public_key.

        该接口用于设置公钥。

        https://developer.work.weixin.qq.com/document/path/99961

        Args:
            **fields: SetPublicKeyBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 public_key、public_key_ver。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/set_public_key",
            json=self._checked_body(SetPublicKeyBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_receive_callback(
        self, **fields: Unpack[SetReceiveCallbackBody]
    ) -> StatusResponse:
        """接口英文名：set_receive_callback.

        该接口用于设置专区接收回调事件。

        https://developer.work.weixin.qq.com/document/path/99963

        Args:
            **fields: SetReceiveCallbackBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 program_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/set_receive_callback",
            json=self._checked_body(SetReceiveCallbackBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def sync_call_program(
        self, **fields: Unpack[SyncCallProgramBody]
    ) -> SyncCallProgramResponse:
        """接口英文名：sync_call_program.

        该接口用于应用同步调用专区程序。

        https://developer.work.weixin.qq.com/document/path/99965

        Args:
            **fields: SyncCallProgramBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 program_id、ability_id、request_data。

        Returns:
            SyncCallProgramResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/chatdata/sync_call_program",
            json=self._checked_body(SyncCallProgramBody, fields),
            result_processor=response_parser(SyncCallProgramResponse),
        )

    @renamed_keywords(type="media_type")
    @validate_request
    def upload_media(self, *, media_type: str, media: Upload) -> MediaUploadResponse:
        """接口英文名：upload_media.

        该接口用于上传临时文件到专区。

        https://developer.work.weixin.qq.com/document/path/100174

        Args:
            media_type: 上传素材的类型，按此接口支持的微信素材类型填写。
            media: 要上传的文件，可传字节、二进制文件对象或含文件名的元组。

        Returns:
            MediaUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._upload(
            "/cgi-bin/chatdata/upload_media",
            params=MediaTypeParams(media_type=media_type).to_payload(),
            media=media,
            result_processor=response_parser(MediaUploadResponse),
        )
