"""企业微信 message 数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional, get_args

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import BinaryFlag, RequestFields
from ..core.models import StatusResponse as StatusResponse
from .message_content import (
    MaterialNews,
    MediaMessage,
    MiniProgramNotice,
    NewsMessage,
    TaskCard,
    TemplateCard,
    TextCard,
    TextMessage,
    VideoMessage,
    _check_interactive_card,
)


class RecallBody(TypedDict, total=False):
    """撤回应用消息的 JSON 业务字段.

    Attributes:
        msg_id: 消息ID。从应用发送消息接口处获得，协议字段 msgid，必填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid", min_length=1)]]


class SendResponse(StatusResponse):
    """向指定成员、部门或标签发送应用消息的返回字段.

    Attributes:
        invalid_user: 不合法的userid，不区分大小写，统一转为小写，协议字段 invaliduser。
        invalid_party: 不合法的partyid，协议字段 invalidparty。
        invalid_tag: 不合法的标签id，协议字段 invalidtag。
        unlicensed_user: 没有基础接口许可(包含已过期)的userid，协议字段 unlicenseduser。
        msg_id: 消息id，用于撤回应用消息，协议字段 msgid。
        response_code: 仅消息类型为“按钮交互型”，“投票选择型”和“多项选择型”，以及填写了action_menu字段的文本通知型、图文展示型的模板卡片消息返回，应用可使用 response_code 更新模板卡片消息，72 小时内有效且只能使用一次。
    """

    invalid_user: Optional[str] = Field(
        None,
        alias="invaliduser",
        description="不合法的userid，不区分大小写，统一转为小写",
    )
    invalid_party: Optional[str] = Field(
        None, alias="invalidparty", description="不合法的partyid"
    )
    invalid_tag: Optional[str] = Field(
        None, alias="invalidtag", description="不合法的标签id"
    )
    unlicensed_user: Optional[str] = Field(
        None, alias="unlicenseduser", description="没有基础接口许可(包含已过期)的userid"
    )
    msg_id: Optional[str] = Field(
        None, alias="msgid", min_length=1, description="消息id，用于撤回应用消息"
    )
    response_code: Optional[str] = Field(
        None,
        description="仅消息类型为“按钮交互型”，“投票选择型”和“多项选择型”，以及填写了action_menu字段的文本通知型、图文展示型的模板卡片消息返回，应用可使用response_code调用更新模版卡片消息接口，72小时内有效，且只能使用一次",
    )


class ButtonUpdate(RequestFields, total=False):
    """替换卡片中的交互按钮.

    Attributes:
        replace_name: 必填。替换原按钮的文案。
    """

    replace_name: Required[str]


class UpdateTemplateCardBody(TypedDict, total=False):
    """更新模版卡片消息的 JSON 业务字段.

    Attributes:
        user_ids: 企业的成员ID列表（最多支持1000个），协议字段 userids。
        party_ids: 企业的部门ID列表（最多支持100个），协议字段 partyids。
        tag_ids: 企业的标签ID列表（最多支持100个），协议字段 tagids。
        at_all: 更新整个任务接收人员，协议字段 atall。
        agent_id: 企业应用标识，协议字段 agentid，必填。
        response_code: 用于更新卡片的响应码，从发送结果或回调中获取，72 小时内有效且只能使用一次，必填。
        button: 只更新按钮时提供，例如 {"replace_name": "已处理"}。
        template_card: 更新卡片时提供，和 button 至少传一项。
        enable_id_trans: 表示是否开启id转译，0表示否，1表示是，默认0。
    """

    user_ids: Annotated[list[str], Field(alias="userids", max_length=1000)]
    party_ids: Annotated[list[int], Field(alias="partyids", max_length=100)]
    tag_ids: Annotated[list[int], Field(alias="tagids", max_length=100)]
    at_all: Annotated[int, Field(alias="atall")]
    agent_id: Required[Annotated[int, Field(alias="agentid", gt=0)]]
    response_code: Required[str]
    button: ButtonUpdate
    template_card: TemplateCard
    enable_id_trans: BinaryFlag


class UpdateTemplateCardResponse(StatusResponse):
    """更新模版卡片消息的返回字段.

    Attributes:
        invalid_user: 无效的接收成员标识，协议字段 invaliduser。
    """

    invalid_user: Optional[list[str]] = Field(
        None, alias="invaliduser", description="invaliduser"
    )


MessageType = Literal[
    "text",
    "image",
    "voice",
    "video",
    "file",
    "textcard",
    "news",
    "mpnews",
    "markdown",
    "miniprogram_notice",
    "interactive_taskcard",
    "template_card",
]


class DeliveryOptions(TypedDict, total=False):
    """应用消息接收人和投递选项.

    Attributes:
        to_user: 未指定部门和标签时必填。用 | 分隔最多 1000 个 UserID，"@all" 发给全员，协议字段 touser。
        to_party: 未指定成员和标签时必填。用 | 分隔最多 100 个部门 ID。全员消息忽略此项，协议字段 toparty。
        to_tag: 未指定成员和部门时必填。用 | 分隔最多 100 个标签 ID。全员消息忽略此项，协议字段 totag。
        safe: 0 允许分享，1 限制分享并显示水印，默认 0。
        enable_id_trans: 是否转译 ID，0 关闭，1 开启，默认 0。
        enable_duplicate_check: 是否检查重复消息，0 关闭，1 开启，默认 0。
        duplicate_check_interval: 开启重复检查后的时间间隔，单位为秒，默认 1800，最大 14400。
    """

    to_user: Annotated[str, Field(alias="touser")]
    to_party: Annotated[str, Field(alias="toparty")]
    to_tag: Annotated[str, Field(alias="totag")]
    safe: BinaryFlag
    enable_id_trans: BinaryFlag
    enable_duplicate_check: BinaryFlag
    duplicate_check_interval: Annotated[int, Field(ge=1, le=14400)]


class _MessageContent(DeliveryOptions, total=False):
    """应用消息类型及对应内容.

    Attributes:
        msg_type: 消息类型，例如 "text"、"image"，须同时提供对应内容，协议字段 msgtype，必填。
        text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
        image: msg_type 为 "image" 时必填。图片素材，例如 {"media_id": "IMAGE_ID"}。
        voice: msg_type 为 "voice" 时必填。语音素材。
        video: msg_type 为 "video" 时必填。视频素材及说明。
        file: msg_type 为 "file" 时必填。文件素材。
        text_card: msg_type 为 "textcard" 时必填。文本卡片。
        news: msg_type 为 "news" 时必填。图文列表。
        mp_news: msg_type 为 "mpnews" 时必填。含正文和缩略图的图文列表。
        markdown: msg_type 为 "markdown" 时必填。例如 {"content": "**通知**"}。
        mini_program_notice: msg_type 为 "miniprogram_notice" 时必填。
        interactive_task_card: msg_type 为 "interactive_taskcard" 时必填。任务卡片。
        template_card: msg_type 为 "template_card" 时必填。交互型须提供 main_title.title 和 task_id。按钮交互型须有 1 至 6 个按钮。投票型和多项选择型须有 submit_button，并分别提供 checkbox 或 select_list。
    """

    msg_type: Required[Annotated[MessageType, Field(alias="msgtype")]]
    text: TextMessage
    image: MediaMessage
    voice: MediaMessage
    video: VideoMessage
    file: MediaMessage
    text_card: Annotated[TextCard, Field(alias="textcard")]
    news: NewsMessage
    mp_news: Annotated[MaterialNews, Field(alias="mpnews")]
    markdown: TextMessage
    mini_program_notice: Annotated[MiniProgramNotice, Field(alias="miniprogram_notice")]
    interactive_task_card: Annotated[TaskCard, Field(alias="interactive_taskcard")]
    template_card: TemplateCard


class SendBody(_MessageContent):
    """指定应用 ID 的消息请求.

    Attributes:
        agent_id: 发送消息的应用 ID，协议字段 agentid，必填。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid", gt=0)]]


class SendFields(_MessageContent, total=False):
    """发送消息时按类型校验应用标识.

    Attributes:
        agent_id: 发送消息的应用 ID，协议字段 agentid。仅小程序通知可省略。
    """

    agent_id: Annotated[int, Field(alias="agentid", gt=0)]


def _check_message(body: Mapping[str, Any]) -> None:
    """检查应用消息的接收人、正文与消息类型是否匹配.

    Args:
        body: 完成字段类型校验并使用协议拼写的消息正文。

    Raises:
        ValueError: 接收人、消息类型或正文不符合发送限制。
    """
    if body["msgtype"] == "miniprogram_notice" and body.get("touser") == "@all":
        raise ValueError("A mini program notice cannot target @all")
    # 全员消息保留原始报文，由企业微信忽略部门和标签。
    if body.get("touser") != "@all":
        for key, limit in (("touser", 1000), ("toparty", 100), ("totag", 100)):
            if key in body:
                recipients = body[key].split("|")
                if len(recipients) > limit or not all(r.strip() for r in recipients):
                    raise ValueError(f"Invalid recipients in {key}")
    kind = body["msgtype"]
    if any(key in body and key != kind for key in get_args(MessageType)):
        raise ValueError("Message content must match msgtype")
    content = body[kind]
    if kind in ("text", "markdown"):
        if not 1 <= len(content["content"].encode("utf-8")) <= 2048:
            raise ValueError("Message content must contain 1 to 2048 UTF-8 bytes")
    elif kind in ("image", "video", "voice", "file"):
        if not content["media_id"].strip():
            raise ValueError("media_id cannot be empty")
    elif kind == "template_card":
        _check_interactive_card(content)
    elif kind in ("news", "mpnews"):
        if not 1 <= len(content["articles"]) <= 8:
            raise ValueError("Expected 1 to 8 articles")
        if kind == "news":
            for article in content["articles"]:
                app = bool(article.get("appid"))
                if app != bool(article.get("pagepath")) or (
                    not app and not article.get("url")
                ):
                    raise ValueError(
                        "Each article needs url or both appid and pagepath"
                    )
