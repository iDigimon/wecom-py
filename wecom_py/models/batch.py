"""企业微信 batch 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONValue, RequestFields, StatusResponse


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

    status: JSONValue = Field(
        None,
        description="任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成",
    )
    type: JSONValue = Field(
        None,
        description="操作类型，字节串，目前分别有：1. sync_user(增量更新成员)  2. replace_user(全量覆盖成员)3. replace_party(全量覆盖部门)",
    )
    total: JSONValue = Field(None, description="任务运行总条数")
    percentage: JSONValue = Field(None, description="目前运行百分比，当任务完成时为100")
    result: JSONValue = Field(None, description="详细的处理结果，具体格式参考下面说明")


class InviteBody(TypedDict, total=False):
    """邀请成员的 JSON 业务字段.

    Attributes:
        user: 成员ID列表, 最多支持1000个。
        party: 部门ID列表，最多支持100个。
        tag: 标签ID列表，最多支持100个。
    """

    user: Annotated[list[str], Field(max_length=1000)]
    party: Annotated[list[int], Field(max_length=100)]
    tag: Annotated[list[int], Field(max_length=100)]


class InviteResponse(StatusResponse):
    """邀请成员的返回字段.

    Attributes:
        invalid_user: 非法成员列表，协议字段 invaliduser。
        invalid_party: 非法部门列表，协议字段 invalidparty。
        invalid_tag: 非法标签列表，协议字段 invalidtag。
    """

    invalid_user: JSONValue = Field(
        None, alias="invaliduser", description="非法成员列表"
    )
    invalid_party: JSONValue = Field(
        None, alias="invalidparty", description="非法部门列表"
    )
    invalid_tag: JSONValue = Field(None, alias="invalidtag", description="非法标签列表")


class OpenUserIdToUserIdBody(TypedDict, total=False):
    """将服务商或机器人的密文成员 ID 转为企业 userid的 JSON 业务字段.

    Attributes:
        open_user_id_list: open_userid列表，最多不超过1000个。必须是source_agentid对应的应用所获取，协议字段 open_userid_list，必填。
        source_agent_id: 企业授权的代开发自建应用或第三方应用的agentid，协议字段 source_agentid。
    """

    open_user_id_list: Required[
        Annotated[list[str], Field(alias="open_userid_list", max_length=1000)]
    ]
    source_agent_id: Annotated[int, Field(alias="source_agentid")]


class OpenUserIdToUserIdResponse(StatusResponse):
    """将服务商或机器人的密文成员 ID 转为企业 userid的返回字段.

    Attributes:
        user_id_list: 明文userid，协议字段 userid_list。
        invalid_open_user_id_list: 不合法的open_userid列表，协议字段 invalid_open_userid_list。
    """

    user_id_list: JSONValue = Field(None, alias="userid_list", description="明文userid")
    invalid_open_user_id_list: JSONValue = Field(
        None, alias="invalid_open_userid_list", description="不合法的open_userid列表"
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

    job_id: JSONValue = Field(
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

    job_id: JSONValue = Field(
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

    job_id: JSONValue = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节"
    )


class UserIdToOpenUserIdBody(TypedDict, total=False):
    """将企业 userid 转为服务商的 open_userid的 JSON 业务字段.

    Attributes:
        user_id_list: 获取到的成员ID列表，最多不超过1000个，协议字段 userid_list，必填。
    """

    user_id_list: Required[
        Annotated[list[str], Field(alias="userid_list", max_length=1000)]
    ]


class UserIdToOpenUserIdResponse(StatusResponse):
    """将企业 userid 转为服务商的 open_userid的返回字段.

    Attributes:
        open_user_id_list: 该服务商第三方应用下的成员ID，协议字段 open_userid_list。
        invalid_user_id_list: 转换失败的userid列表，协议字段 invalid_userid_list。
    """

    open_user_id_list: JSONValue = Field(
        None, alias="open_userid_list", description="该服务商第三方应用下的成员ID"
    )
    invalid_user_id_list: JSONValue = Field(
        None, alias="invalid_userid_list", description="转换失败的userid列表"
    )
