"""企业群发任务与发送记录的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)
from .content import CustomerAttachment, CustomerTagGroup, CustomerText


class TagFilter(RequestFields, total=False):
    """筛选群发对象的标签组.

    Attributes:
        group_list: 客户标签条件。
    """

    group_list: list[CustomerTagGroup]


class AddMsgTemplateBody(TypedDict, total=False):
    """创建企业群发的 JSON 业务字段.

    Attributes:
        chat_type: 群发对象。single 表示客户，group 表示客户群，默认值为 single。
        external_user_id: 客户的externaluserid列表，仅在chat_type为single时有效，最多可一次指定1万个客户，协议字段 external_userid。
        chat_id_list: 客户群id列表，仅在chat_type为group时有效，最多可一次指定2000个客户群。指定群id之后，收到任务的群主无须再选择客户群，仅对4.1.10及以上版本的企业微信终端生效。
        tag_filter: 接收客户的标签筛选条件。
        sender: 发送企业群发消息的成员userid，当类型为发送给客户群时必填。
        allow_select: 是否允许成员在待发送客户列表中重新进行选择，默认为false，仅支持客户群发场景。
        text: 群发正文，与 attachments 至少提供一项。
        attachments: 群发附件，最多 9 个，与 text 至少提供一项。
    """

    chat_type: Literal["single", "group"]
    external_user_id: Annotated[list[str], Field(alias="external_userid")]
    chat_id_list: list[str]
    tag_filter: TagFilter
    sender: Annotated[str, Field(min_length=1)]
    allow_select: bool
    text: CustomerText
    attachments: list[CustomerAttachment]


class AddMsgTemplateResponse(StatusResponse):
    """创建企业群发的返回字段.

    Attributes:
        fail_list: 无效或无法发送的external_userid或chatid列表。
        msg_id: 企业群发消息的id，可用于获取群发消息发送结果，协议字段 msgid。
    """

    fail_list: Optional[list[str]] = Field(
        None, description="无效或无法发送的external_userid或chatid列表"
    )
    msg_id: Optional[str] = Field(
        None, alias="msgid", description="企业群发消息的id，可用于获取群发消息发送结果"
    )


class CancelGroupMsgSendBody(TypedDict, total=False):
    """停止企业群发的 JSON 业务字段.

    Attributes:
        msg_id: 群发消息的id，通过接口返回，协议字段 msgid，必填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]


class GetGroupMsgListV2Body(TypedDict, total=False):
    """获取群发记录列表的 JSON 业务字段.

    Attributes:
        chat_type: 查询的群发对象。single 表示客户，group 表示客户群，必填。
        start_time: 群发任务记录开始时间，必填。
        end_time: 群发任务记录结束时间，必填。
        creator: 群发任务创建人企业账号id。
        filter_type: 创建人类型。0：企业发表 1：个人发表 2：所有，包括个人创建以及企业创建，默认情况下为所有类型。
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    chat_type: Required[Literal["single", "group"]]
    start_time: Required[int]
    end_time: Required[int]
    creator: str
    filter_type: IntOption[Literal[0, 1, 2]]
    limit: int
    cursor: str


class GetGroupMsgListV2Response(StatusResponse):
    """获取群发记录列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        group_msg_list: 群发记录列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    group_msg_list: Optional[list[JSONObject]] = Field(None, description="群发记录列表")


class GetGroupMsgSendResultBody(TypedDict, total=False):
    """获取企业群发成员执行结果的 JSON 业务字段.

    Attributes:
        msg_id: 群发消息的id，通过接口返回，协议字段 msgid，必填。
        user_id: 成员标识，协议字段 userid，必填。
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    limit: int
    cursor: str


class GetGroupMsgSendResultResponse(StatusResponse):
    """获取企业群发成员执行结果的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        send_list: 群成员发送结果列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    send_list: Optional[list[JSONObject]] = Field(
        None, description="群成员发送结果列表"
    )


class GetGroupMsgTaskBody(TypedDict, total=False):
    """获取群发成员发送任务列表的 JSON 业务字段.

    Attributes:
        msg_id: 群发消息的id，通过接口返回，协议字段 msgid，必填。
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]
    limit: int
    cursor: str


class GetGroupMsgTaskResponse(StatusResponse):
    """获取群发成员发送任务列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        task_list: 群发成员发送任务列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    task_list: Optional[list[JSONObject]] = Field(
        None, description="群发成员发送任务列表"
    )


class RemindGroupMsgSendBody(TypedDict, total=False):
    """提醒成员群发的 JSON 业务字段.

    Attributes:
        msg_id: 群发消息的id，通过接口返回，协议字段 msgid，必填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]
