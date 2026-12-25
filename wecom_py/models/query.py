"""企业微信接口的查询参数及协议字段名."""

from typing import Annotated, Literal, Optional

from pydantic import Field, model_validator
from typing_extensions import Self

from ..core.models import BaseRequest, max_utf8_bytes


class AccessTokenParams(BaseRequest):
    """Access Token Params 字段.

    Attributes:
        access_token: 查询新企业注册状态返回的 contact_sync.access_token，最短长度 1。
    """

    access_token: str = Field(
        min_length=1, description="查询新企业注册状态返回的 contact_sync.access_token。"
    )


class AgentIdParams(BaseRequest):
    """Agent Id Params 字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid。
    """

    agent_id: Annotated[
        int, Field(alias="agentid", description="目标企业应用的 AgentID。")
    ]


class ChatIdParams(BaseRequest):
    """Chat Id Params 字段.

    Attributes:
        chat_id: 要查询的群聊 ID，协议字段 chatid，最短长度 1。
    """

    chat_id: Annotated[
        str, Field(alias="chatid", min_length=1, description="要查询的群聊 ID。")
    ]


class CodeParams(BaseRequest):
    """Code Params 字段.

    Attributes:
        code: 用户完成网页授权后取得的临时授权码，最短长度 1。
    """

    code: str = Field(min_length=1, description="用户完成网页授权后取得的临时授权码。")


class BoundedCodeParams(CodeParams):
    """最多 512 字节的网页授权码查询参数.

    Attributes:
        code: 用户完成网页授权后取得的临时授权码，非空，最多 512 字节。
    """

    code: Annotated[str, max_utf8_bytes(512)] = Field(
        min_length=1, description="用户完成网页授权后取得的临时授权码。"
    )


class CorpTokenParams(BaseRequest):
    """Corp Token Params 字段.

    Attributes:
        corp_id: 当前调用账号的企业 ID，协议字段 corpid，最短长度 1。
        corp_secret: 当前调用账号的应用密钥，协议字段 corpsecret，最短长度 1。
    """

    corp_id: Annotated[
        str, Field(alias="corpid", min_length=1, description="当前调用账号的企业 ID")
    ]
    corp_secret: Annotated[
        str,
        Field(alias="corpsecret", min_length=1, description="当前调用账号的应用密钥"),
    ]


class DepartmentIdParams(BaseRequest):
    """Department Id Params 字段.

    Attributes:
        department_id: 要操作的通讯录部门 ID，协议字段 id。
    """

    department_id: Annotated[
        int, Field(alias="id", description="要操作的通讯录部门 ID。")
    ]


class ExternalContactParams(BaseRequest):
    """External Contact Params 字段.

    Attributes:
        external_user_id: 要查询的外部联系人 ID，协议字段 external_userid，最短长度 1。
        cursor: 翻页游标，首次查询可省略，续页传上次返回的 next_cursor。
    """

    external_user_id: Annotated[
        str,
        Field(
            alias="external_userid", min_length=1, description="要查询的外部联系人 ID。"
        ),
    ]
    cursor: Optional[str] = Field(
        None, description="翻页游标，首次查询可省略，续页传上次返回的 next_cursor。"
    )


class GroupIdParams(BaseRequest):
    """Group Id Params 字段.

    Attributes:
        group_id: 邮件群组的邮箱地址，用作群组 ID，协议字段 groupid，最短长度 1。
    """

    group_id: Annotated[
        str,
        Field(
            alias="groupid",
            min_length=1,
            description="邮件群组的邮箱地址，用作群组 ID。",
        ),
    ]


class JobIdParams(BaseRequest):
    """Job Id Params 字段.

    Attributes:
        job_id: 提交任务时接口返回的任务 ID，协议字段 jobid，最短长度 1。
    """

    job_id: Annotated[
        str,
        Field(alias="jobid", min_length=1, description="提交任务时接口返回的任务 ID。"),
    ]


class BoundedJobIdParams(JobIdParams):
    """任务 ID 不超过 64 字节的查询参数.

    Attributes:
        job_id: 提交任务时接口返回的任务 ID，协议字段 jobid，非空，最多 64 字节。
    """

    job_id: Annotated[
        str,
        max_utf8_bytes(64),
        Field(alias="jobid", min_length=1, description="提交任务时接口返回的任务 ID。"),
    ]


class JsCodeToSessionParams(BaseRequest):
    """Js Code To Session Params 字段.

    Attributes:
        js_code: 小程序登录时取得的临时登录凭证，最短长度 1。
        grant_type: 小程序登录码的授权类型。
    """

    js_code: str = Field(min_length=1, description="小程序登录时取得的临时登录凭证。")
    grant_type: Literal["authorization_code"] = Field(
        default="authorization_code", description="小程序登录码的授权类型"
    )


class LivingIdParams(BaseRequest):
    """Living Id Params 字段.

    Attributes:
        living_id: 待查询直播的 ID，协议字段 livingid，最短长度 1。
    """

    living_id: Annotated[
        str, Field(alias="livingid", min_length=1, description="待查询直播的 ID。")
    ]


class MailGroupSearchParams(BaseRequest):
    """Mail Group Search Params 字段.

    Attributes:
        fuzzy: 搜索模式，1 表示模糊搜索，0 表示获取全部。
        group_id: 模糊搜索邮件群组时用于匹配邮箱地址的搜索词，协议字段 groupid。
    """

    fuzzy: int = Field(
        ge=0, le=1, description="搜索模式，1 表示模糊搜索，0 表示获取全部。"
    )
    group_id: Annotated[
        Optional[str],
        Field(
            alias="groupid", description="模糊搜索邮件群组时用于匹配邮箱地址的搜索词。"
        ),
    ] = None


class MailSearchParams(BaseRequest):
    """Mail Search Params 字段.

    Attributes:
        fuzzy: 搜索模式，1 表示模糊搜索，0 表示获取全部。
        email: 用于匹配公共邮箱的邮件地址。
    """

    fuzzy: int = Field(
        ge=0, le=1, description="搜索模式，1 表示模糊搜索，0 表示获取全部。"
    )
    email: Optional[str] = Field(None, description="用于匹配公共邮箱的邮件地址。")


class MediaTypeParams(BaseRequest):
    """Media Type Params 字段.

    Attributes:
        media_type: 上传素材的类型，按此接口支持的微信素材类型填写，协议字段 type，最短长度 1。
    """

    media_type: Annotated[
        str,
        Field(
            alias="type",
            min_length=1,
            description="上传素材的类型，按此接口支持的微信素材类型填写。",
        ),
    ]


class MemberDepartmentParams(BaseRequest):
    """Member Department Params 字段.

    Attributes:
        department_id: 用于限定查询范围的部门 ID。
    """

    department_id: int = Field(description="用于限定查询范围的部门 ID。")


class MessageDebugParams(BaseRequest):
    """Message Debug Params 字段.

    Attributes:
        debug: 传 1 开启接口调试，可从错误响应获取额外的排查信息。
    """

    debug: Optional[int] = Field(
        None,
        ge=0,
        le=1,
        description="传 1 开启接口调试，可从错误响应获取额外的排查信息。",
    )


class OpenKfIdParams(BaseRequest):
    """Open Kf Id Params 字段.

    Attributes:
        open_kf_id: 要查询接待人员的微信客服账号 ID，协议字段 open_kfid，最短长度 1。
    """

    open_kf_id: Annotated[
        str,
        Field(
            alias="open_kfid",
            min_length=1,
            description="要查询接待人员的微信客服账号 ID。",
        ),
    ]


class OptionalDepartmentIdParams(BaseRequest):
    """Optional Department Id Params 字段.

    Attributes:
        department_id: 用于限定查询范围的部门 ID，协议字段 id。
    """

    department_id: Annotated[
        Optional[int], Field(alias="id", description="用于限定查询范围的部门 ID。")
    ] = None


class ResponseCodeParams(BaseRequest):
    """Response Code Params 字段.

    Attributes:
        response_code: 机器人收到消息时取得的响应码，用于回复该消息，最短长度 1。
    """

    response_code: str = Field(
        min_length=1, description="机器人收到消息时取得的响应码，用于回复该消息。"
    )


class RobotIdParams(BaseRequest):
    """Robot Id Params 字段.

    Attributes:
        robot_id: 会话存档记录中要查询的机器人 ID，最短长度 1。
    """

    robot_id: str = Field(min_length=1, description="会话存档记录中要查询的机器人 ID。")


class ServiceMediaParams(BaseRequest):
    """Service Media Params 字段.

    Attributes:
        media_type: 上传素材的类型，按此接口支持的微信素材类型填写，协议字段 type，最短长度 1。
        attachment_type: 收银台场景填 3，普通临时素材上传时省略。
    """

    media_type: Annotated[
        str,
        Field(
            alias="type",
            min_length=1,
            description="上传素材的类型，按此接口支持的微信素材类型填写。",
        ),
    ]
    attachment_type: Optional[int] = Field(
        None, description="收银台场景填 3，普通临时素材上传时省略。"
    )


class SizeTypeParams(BaseRequest):
    """Size Type Params 字段.

    Attributes:
        size_type: 加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。
    """

    size_type: Optional[int] = Field(
        None,
        ge=1,
        le=4,
        description="加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。",
    )


class TagIdParams(BaseRequest):
    """Tag Id Params 字段.

    Attributes:
        tag_id: 待操作的通讯录标签 ID，协议字段 tagid。
    """

    tag_id: Annotated[int, Field(alias="tagid", description="待操作的通讯录标签 ID。")]


class TicketTypeParams(BaseRequest):
    """Ticket Type Params 字段.

    Attributes:
        ticket_type: agent_config 用于应用 JS-SDK 签名，wx_card 用于卡券签名，协议字段 type。
    """

    ticket_type: Annotated[
        Literal["agent_config", "wx_card"],
        Field(
            alias="type",
            description="agent_config 用于应用 JS-SDK 签名，wx_card 用于卡券签名。",
        ),
    ]


class UploadAttachmentParams(BaseRequest):
    """按附件用途限定可上传的素材类型.

    Attributes:
        media_type: 朋友圈支持图片、视频，商品图册只支持图片。
        attachment_type: 附件用途，1 表示客户朋友圈，2 表示商品图册。
    """

    media_type: Literal["image", "video"]
    attachment_type: int = Field(ge=1, le=2)

    @model_validator(mode="after")
    def _check_attachment(self) -> Self:
        """校验商品图册的附件类型.

        Returns:
            已校验的附件参数。

        Raises:
            ValueError: 尝试将视频上传到商品图册。
        """
        if self.attachment_type == 2 and self.media_type != "image":
            raise ValueError("Product albums only support images")
        return self


class UserIdParams(BaseRequest):
    """User Id Params 字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，最短长度 1。
    """

    user_id: Annotated[
        str,
        Field(alias="userid", min_length=1, description="企业通讯录中的成员 UserID。"),
    ]


class BoundedUserIdParams(UserIdParams):
    """成员 ID 不超过 64 字节的查询参数.

    Attributes:
        user_id: 成员标识，协议字段 userid，非空，最多 64 字节。
    """

    user_id: Annotated[
        str,
        max_utf8_bytes(64),
        Field(alias="userid", min_length=1, description="企业通讯录中的成员 UserID。"),
    ]


class WebhookKeyParams(BaseRequest):
    """Webhook Key Params 字段.

    Attributes:
        key: 目标 Webhook 地址中的 key，最短长度 1。
    """

    key: str = Field(min_length=1, description="目标 Webhook 地址中的 key。")


class WebhookUploadParams(BaseRequest):
    """Webhook Upload Params 字段.

    Attributes:
        key: Webhook 地址中的 key，用于标识目标群机器人，最短长度 1。
        media_type: 上传素材的类型，按此接口支持的微信素材类型填写，协议字段 type，最短长度 1。
    """

    key: str = Field(
        min_length=1, description="Webhook 地址中的 key，用于标识目标群机器人。"
    )
    media_type: Annotated[
        str,
        Field(
            alias="type",
            min_length=1,
            description="上传素材的类型，按此接口支持的微信素材类型填写。",
        ),
    ]


class MediaIdParams(BaseRequest):
    """Media Id Params 字段.

    Attributes:
        media_id: 企业微信返回的素材标识，最短长度 1。
    """

    media_id: str = Field(min_length=1, description="企业微信返回的素材标识")
