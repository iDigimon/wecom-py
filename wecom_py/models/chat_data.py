"""企业微信 chat_data 数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictBool, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, JSONValue, RequestFields, UInt32
from ..core.models import StatusResponse as StatusResponse
from .multipart import (
    MediaUploadResponse as MediaUploadResponse,
)


class SensitiveInfoConfig(RequestFields, total=False):
    """会话内容的敏感信息隐藏规则.

    Attributes:
        hide_mobile: 隐藏手机号码。
        hide_idcard: 隐藏身份证号码。
        hide_bankno: 隐藏银行卡号。
    """

    hide_mobile: bool
    hide_idcard: bool
    hide_bankno: bool


class AsyncProgramResultBody(TypedDict, total=False):
    """获取专区程序任务结果的 JSON 业务字段.

    Attributes:
        job_id: 任务id，协议字段 jobid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class AsyncProgramResultResponse(StatusResponse):
    """获取专区程序任务结果的返回字段.

    Attributes:
        response_err_code: 上报异步任务结果中上报的errcode，协议字段 response_errcode。
        response_data: 上报异步任务结果中上报的result。
    """

    response_err_code: Optional[StrictInt] = Field(
        None, alias="response_errcode", description="上报异步任务结果中上报的errcode"
    )
    response_data: Optional[str] = Field(
        None, description="上报异步任务结果中上报的result"
    )


class AsyncProgramTaskBody(TypedDict, total=False):
    """创建专区程序调用任务的 JSON 业务字段.

    Attributes:
        program_id: 应用关联的程序id，必填。
        ability_id: 程序关联的能力id，必填。
        request_data: 请求的输入JSON，要求与配置的格式匹配，必填。
    """

    program_id: Required[str]
    ability_id: Required[str]
    request_data: Required[JSONValue]


class AsyncProgramTaskResponse(StatusResponse):
    """创建专区程序调用任务的返回字段.

    Attributes:
        job_id: 任务id，协议字段 jobid。
    """

    job_id: Optional[str] = Field(None, alias="jobid", description="任务id")


class CheckDebugModeBody(TypedDict, total=False):
    """获取专区调试模式状态的 JSON 业务字段.

    Attributes:
        program_id: 应用关联的程序id，必填。
    """

    program_id: Required[str]


class CheckDebugModeResponse(StatusResponse):
    """获取专区调试模式状态的返回字段.

    Attributes:
        debug_mode_status: 程序当前的调试模式状态，1为关闭，2为开启。
    """

    debug_mode_status: Optional[StrictInt] = Field(
        None, description="程序当前的调试模式状态，1为关闭，2为开启"
    )


class CloseDebugModeBody(TypedDict, total=False):
    """关闭专区调试模式的 JSON 业务字段.

    Attributes:
        program_id: 应用关联的程序id，必填。
    """

    program_id: Required[str]


class GetAuthUserListBody(TypedDict, total=False):
    """获取会话存档授权成员列表的 JSON 业务字段.

    Attributes:
        cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
        limit: 本次查询返回的最大条数。不超过1000，默认200条。
    """

    cursor: str
    limit: Annotated[int, Field(le=1000)]


class GetAuthUserListResponse(StatusResponse):
    """获取会话存档授权成员列表的返回字段.

    Attributes:
        auth_user_list: 生效成员列表，详见**AuthUser。
        next_cursor: 下一次查询时使用，将值填到请求包的cursor字段中。
        has_more: 是否还有更多未拉取的数据，1：是。
    """

    auth_user_list: Optional[list[JSONObject]] = Field(
        None, description="生效成员列表，详见**AuthUser"
    )
    next_cursor: Optional[str] = Field(
        None, description="下一次查询时使用，将值填到请求包的cursor字段中"
    )
    has_more: Optional[Union[StrictBool, StrictInt]] = Field(
        None, description="是否还有更多未拉取的数据，1：是"
    )


class GetCorpAuthInfoResponse(StatusResponse):
    """获取数据与智能专区授权信息的返回字段.

    Attributes:
        auth_edition_list: 企业授权的会话版本。
    """

    auth_edition_list: Optional[list[JSONObject]] = Field(
        None, description="企业授权的会话版本"
    )


class GetHideSensitiveInfoConfigBody(TypedDict, total=False):
    """获取成员会话组件敏感信息隐藏配置的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetHideSensitiveInfoConfigResponse(StatusResponse):
    """获取成员会话组件敏感信息隐藏配置的返回字段.

    Attributes:
        config: 敏感信息隐藏配置，详见Config结构说明。
    """

    config: Optional[JSONObject] = Field(
        None, description="敏感信息隐藏配置，详见Config结构说明"
    )


class GetLogLevelBody(TypedDict, total=False):
    """获取当前日志打印级别的 JSON 业务字段.

    Attributes:
        program_id: 应用关联的程序id，必填。
    """

    program_id: Required[str]


class GetLogLevelResponse(StatusResponse):
    """获取当前日志打印级别的返回字段.

    Attributes:
        log_level: 日志级别。
    """

    log_level: Optional[int] = Field(None, description="日志级别")


class OpenDebugModeBody(TypedDict, total=False):
    """开启专区调试模式的 JSON 业务字段.

    Attributes:
        program_id: 应用关联的程序id，必填。
        debug_token: 程序的调试凭证，必填。
    """

    program_id: Required[str]
    debug_token: Required[str]


class SetHideSensitiveInfoConfigBody(TypedDict, total=False):
    """设置成员会话组件敏感信息隐藏配置的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        config: 敏感信息隐藏配置，详见Config结构说明，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    config: Required[SensitiveInfoConfig]


class SetLogLevelBody(TypedDict, total=False):
    """设置日志打印级别的 JSON 业务字段.

    Attributes:
        program_id: 应用关联的程序id，必填。
        log_level: 日志级别，必填。
    """

    program_id: Required[str]
    log_level: Required[UInt32]


class SetPublicKeyBody(TypedDict, total=False):
    """设置公钥的 JSON 业务字段.

    Attributes:
        public_key: 开发者为该企业生成的公钥，可以参考下方使用openssl命令生成，必填。
        public_key_ver: 公钥对应的版本号，当重复调用该接口更换公钥时要求比旧公钥版本号大，必填。
    """

    public_key: Required[str]
    public_key_ver: Required[int]


class SetReceiveCallbackBody(TypedDict, total=False):
    """设置专区接收回调事件的 JSON 业务字段.

    Attributes:
        program_id: 应用关联的程序id，同一个应用只能设置一个程序接收。若先设置了程序A接收，再调用该接口设置程序B时，会更改为程序B接收，必填。
    """

    program_id: Required[str]


class SyncCallProgramBody(TypedDict, total=False):
    """应用同步调用专区程序的 JSON 业务字段.

    Attributes:
        program_id: 应用关联的程序id，必填。
        ability_id: 程序关联的能力id，必填。
        notify_id: 专区通知应用时返回的通知 ID。
        request_data: 请求的输入JSON，要求与配置的输入协议格式匹配，如需使用，请留意Java版本demo的输入无需在request_data内包裹一层input对象，必填。
    """

    program_id: Required[str]
    ability_id: Required[str]
    notify_id: str
    request_data: Required[JSONValue]


class SyncCallProgramResponse(StatusResponse):
    """应用同步调用专区程序的返回字段.

    Attributes:
        response_data: 专区程序的输出结果，为自定义的JSON字符串，要求与管理端配置的**输出协议**格式匹配，如需使用专区程序示例，请留意Java版本的demo没有在输出的response_data内包裹一层output对象。
    """

    response_data: Optional[str] = Field(
        None,
        description="专区程序的输出结果，为自定义的JSON字符串，要求与管理端配置的**输出协议**格式匹配，如需使用专区程序示例，请留意Java版本的demo没有在输出的response_data内包裹一层output对象",
    )
