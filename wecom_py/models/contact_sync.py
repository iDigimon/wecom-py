"""通讯录同步任务的数据模型."""

from typing import Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, RequestFields, StatusResponse


class BatchCallback(RequestFields, total=False):
    """批量任务完成后的回调配置.

    Attributes:
        url: 接收回调事件的地址。
        token: 验证回调来源的令牌。
        encodingaeskey: 回调消息的加密密钥。
    """

    url: str
    token: str
    encodingaeskey: str


class GetResultResponse(StatusResponse):
    """获取异步任务结果的返回字段.

    Attributes:
        status: 任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成。
        type: 操作类型，字节串，目前分别有：1. sync_user(增量更新成员) 2. replace_user(全量覆盖成员)3. replace_party(全量覆盖部门)。
        total: 任务运行总条数。
        percentage: 目前运行百分比，当任务完成时为100。
        result: 详细的处理结果，具体格式参考下面说明。
    """

    status: Optional[StrictInt] = Field(
        None,
        description="任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成",
    )
    type: Optional[str] = Field(
        None,
        description="操作类型，字节串，目前分别有：1. sync_user(增量更新成员)  2. replace_user(全量覆盖成员)3. replace_party(全量覆盖部门)",
    )
    total: Optional[StrictInt] = Field(None, description="任务运行总条数")
    percentage: Optional[StrictInt] = Field(
        None, description="目前运行百分比，当任务完成时为100"
    )
    result: Optional[list[JSONObject]] = Field(
        None, description="详细的处理结果，具体格式参考下面说明"
    )


class ReplacePartyBody(TypedDict, total=False):
    """全量覆盖部门的 JSON 业务字段.

    Attributes:
        media_id: 上传的csv文件的media_id，必填。
        callback: 回调信息。如填写该项则任务完成后，通过callback推送事件给企业。具体请参考应用回调模式中的相应选项。
    """

    media_id: Required[str]
    callback: BatchCallback


class ReplacePartyResponse(StatusResponse):
    """全量覆盖部门的返回字段.

    Attributes:
        job_id: 异步任务id，最大长度为64字节，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节"
    )


class ReplaceUserBody(TypedDict, total=False):
    """全量覆盖成员的 JSON 业务字段.

    Attributes:
        media_id: 上传的csv文件的media_id，必填。
        to_invite: 是否邀请新建的成员使用企业微信（将通过微信服务通知或短信或邮件下发邀请，每天自动下发一次，最多持续3个工作日），默认值为true。
        callback: 回调信息。如填写该项则任务完成后，通过callback推送事件给企业。具体请参考应用回调模式中的相应选项。
    """

    media_id: Required[str]
    to_invite: bool
    callback: BatchCallback


class ReplaceUserResponse(StatusResponse):
    """全量覆盖成员的返回字段.

    Attributes:
        job_id: 异步任务id，最大长度为64字节，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节"
    )


class SyncUserBody(TypedDict, total=False):
    """增量更新成员的 JSON 业务字段.

    Attributes:
        media_id: 上传的csv文件的media_id，必填。
        to_invite: 是否邀请新建的成员使用企业微信（将通过微信服务通知或短信或邮件下发邀请，每天自动下发一次，最多持续3个工作日），默认值为true。
        callback: 回调信息。如填写该项则任务完成后，通过callback推送事件给企业。具体请参考应用回调模式中的相应选项。
    """

    media_id: Required[str]
    to_invite: bool
    callback: BatchCallback


class SyncUserResponse(StatusResponse):
    """增量更新成员的返回字段.

    Attributes:
        job_id: 异步任务id，最大长度为64字节，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节"
    )
