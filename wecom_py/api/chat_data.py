"""企业微信 chat_data 接口."""

from typing import Literal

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

    def get_async_program_result(
        self, **fields: Unpack[AsyncProgramResultBody]
    ) -> AsyncProgramResultResponse:
        """接口英文名：async_program_result.

        该接口用于获取专区程序任务结果。

        https://developer.work.weixin.qq.com/document/path/99966

        Args:
            **fields: AsyncProgramResultBody 定义的关键字参数。
                job_id: 必填。任务id，协议字段 jobid。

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

    def create_async_program_task(
        self, **fields: Unpack[AsyncProgramTaskBody]
    ) -> AsyncProgramTaskResponse:
        """接口英文名：async_program_task.

        该接口用于创建专区程序调用任务。

        https://developer.work.weixin.qq.com/document/path/99966

        Args:
            **fields: AsyncProgramTaskBody 定义的关键字参数。
                program_id: 必填。应用关联的程序id。
                ability_id: 必填。程序关联的能力id。
                request_data: 必填。请求的输入JSON，要求与配置的格式匹配。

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
            **fields: CheckDebugModeBody 定义的关键字参数。
                program_id: 必填。应用关联的程序id。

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
            **fields: CloseDebugModeBody 定义的关键字参数。
                program_id: 必填。应用关联的程序id。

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
            **fields: GetAuthUserListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
                limit: 本次查询返回的最大条数。不超过1000，默认200条。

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
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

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
            **fields: GetHideSensitiveInfoConfigBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。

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
            **fields: GetLogLevelBody 定义的关键字参数。
                program_id: 必填。应用关联的程序id。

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
            **fields: OpenDebugModeBody 定义的关键字参数。
                program_id: 必填。应用关联的程序id。
                debug_token: 必填。程序的调试凭证。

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
            **fields: SetHideSensitiveInfoConfigBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。
                config: 必填。敏感信息隐藏配置，详见Config结构说明。可传 hide_mobile、hide_idcard、hide_bankno。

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
            **fields: SetLogLevelBody 定义的关键字参数。
                program_id: 必填。应用关联的程序id。
                log_level: 必填。日志级别。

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
            **fields: SetPublicKeyBody 定义的关键字参数。
                public_key: 必填。开发者为该企业生成的公钥，可以参考下方使用openssl命令生成。
                public_key_ver: 必填。公钥对应的版本号，当重复调用该接口更换公钥时要求比旧公钥版本号大。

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
            **fields: SetReceiveCallbackBody 定义的关键字参数。
                program_id: 必填。应用关联的程序id，同一个应用只能设置一个程序接收。
                    若先设置了程序A接收，再调用该接口设置程序B时，会更改为程序B接收。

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
            **fields: SyncCallProgramBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                program_id: 必填。应用关联的程序id。
                ability_id: 必填。程序关联的能力id。
                request_data: 必填。请求的输入JSON，要求与配置的输入协议格式匹配，如需使用，
                    请留意Java版本demo的输入无需在request_data内包裹一层input对象。
                notify_id: 专区通知应用时返回的通知 ID。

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
    def upload_media(
        self, *, media_type: Literal["file"], media: Upload
    ) -> MediaUploadResponse:
        """接口英文名：upload_media.

        该接口用于上传临时文件到专区。

        https://developer.work.weixin.qq.com/document/path/100174

        Args:
            media_type: 上传的素材类型，支持 file。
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
