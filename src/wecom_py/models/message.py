"""企业微信 message 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, JSONValue
from ..core.models import StatusResponse as StatusResponse


class RecallBody(TypedDict, total=False):
    """撤回应用消息的 JSON 业务字段.

    Attributes:
        msg_id: 消息ID。从应用发送消息接口处获得，协议字段 msgid，必填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]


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

    invalid_user: JSONValue = Field(
        None,
        alias="invaliduser",
        description="不合法的userid，不区分大小写，统一转为小写",
    )
    invalid_party: JSONValue = Field(
        None, alias="invalidparty", description="不合法的partyid"
    )
    invalid_tag: JSONValue = Field(
        None, alias="invalidtag", description="不合法的标签id"
    )
    unlicensed_user: JSONValue = Field(
        None, alias="unlicenseduser", description="没有基础接口许可(包含已过期)的userid"
    )
    msg_id: JSONValue = Field(
        None, alias="msgid", description="消息id，用于撤回应用消息"
    )
    response_code: JSONValue = Field(
        None,
        description="仅消息类型为“按钮交互型”，“投票选择型”和“多项选择型”，以及填写了action_menu字段的文本通知型、图文展示型的模板卡片消息返回，应用可使用response_code调用更新模版卡片消息接口，72小时内有效，且只能使用一次",
    )


class UpdateTemplateCardBody(TypedDict, total=False):
    """更新模版卡片消息的 JSON 业务字段.

    Attributes:
        user_ids: 企业的成员ID列表（最多支持1000个），协议字段 userids。
        party_ids: 企业的部门ID列表（最多支持100个），协议字段 partyids。
        tag_ids: 企业的标签ID列表（最多支持100个），协议字段 tagids。
        at_all: 更新整个任务接收人员，协议字段 atall。
        agent_id: 企业应用标识，协议字段 agentid，必填。
        response_code: 更新卡片所需要消费的code，可通过发消息接口和回调接口返回值获取，一个code只能调用一次该接口，且只能在72小时内调用，必填。
        button: 模板卡片按钮的更新内容。
        template_card: 模板卡片的完整内容。
        enable_id_trans: 表示是否开启id转译，0表示否，1表示是，默认0。
    """

    user_ids: Annotated[list[str], Field(alias="userids")]
    party_ids: Annotated[list[int], Field(alias="partyids")]
    tag_ids: Annotated[list[int], Field(alias="tagids")]
    at_all: Annotated[int, Field(alias="atall")]
    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    response_code: Required[str]
    button: JSONObject
    template_card: JSONObject
    enable_id_trans: int


class UpdateTemplateCardResponse(StatusResponse):
    """更新模版卡片消息的返回字段.

    Attributes:
        invalid_user: 无效的接收成员标识，协议字段 invaliduser。
    """

    invalid_user: JSONValue = Field(
        None, alias="invaliduser", description="invaliduser"
    )


class SendBody(TypedDict, total=False):
    """应用消息的顶层请求字段.

    Attributes:
        to_user: 接收成员，协议字段 touser。
        to_party: 接收部门，协议字段 toparty。
        to_tag: 接收标签，协议字段 totag。
        agent_id: 企业应用标识，协议字段 agentid，必填。
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype，必填。
        text: 文本消息内容。
        image: 图片消息内容。
        voice: 语音消息内容。
        video: 视频消息内容。
        file: 文件消息内容。
        text_card: 文本卡片消息内容，协议字段 textcard。
        news: 图文消息条目。
        mp_news: 图文素材消息内容，协议字段 mpnews。
        markdown: Markdown 格式的消息内容。
        mini_program_notice: 小程序通知消息内容，协议字段 miniprogram_notice。
        interactive_task_card: 任务卡片的交互配置，协议字段 interactive_taskcard。
        template_card: 模板卡片的完整内容。
        safe: 表示是否是保密消息，0表示可对外分享，1表示不能分享且内容显示水印，默认为0。
        enable_id_trans: 表示是否开启id转译，0表示否，1表示是，默认0。
        enable_duplicate_check: 表示是否开启重复消息检查，0表示否，1表示是，默认0。
        duplicate_check_interval: 表示是否重复消息检查的时间间隔，默认1800s，最大不超过4小时。
    """

    to_user: Annotated[str, Field(alias="touser")]
    to_party: Annotated[str, Field(alias="toparty")]
    to_tag: Annotated[str, Field(alias="totag")]
    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    msg_type: Required[Annotated[str, Field(alias="msgtype")]]
    text: JSONObject
    image: JSONObject
    voice: JSONObject
    video: JSONObject
    file: JSONObject
    text_card: Annotated[JSONObject, Field(alias="textcard")]
    news: JSONObject
    mp_news: Annotated[JSONObject, Field(alias="mpnews")]
    markdown: JSONObject
    mini_program_notice: Annotated[JSONObject, Field(alias="miniprogram_notice")]
    interactive_task_card: Annotated[JSONObject, Field(alias="interactive_taskcard")]
    template_card: JSONObject
    safe: int
    enable_id_trans: int
    enable_duplicate_check: int
    duplicate_check_interval: int
