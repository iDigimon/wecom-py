"""企业微信 kf.kf 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class AddContactWayBody(TypedDict, total=False):
    """获取客服账号链接的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        scene: 场景值，字符串类型，由开发者自定义。不多于32字节字符串取值范围(正则表达式)：[0-9a-zA-Z_-]*。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    scene: str


class AddContactWayResponse(StatusResponse):
    """获取客服账号链接的返回字段.

    Attributes:
        url: 客服链接，开发者可将该链接嵌入到H5页面中，用户点击链接即可向对应的微信客服账号发起咨询。
    """

    url: Optional[str] = Field(
        None,
        description="客服链接，开发者可将该链接嵌入到H5页面中，用户点击链接即可向对应的微信客服账号发起咨询",
    )


class GetCorpStatisticBody(TypedDict, total=False):
    """获取「客户数据统计」企业汇总数据的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        start_time: 起始日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
        end_time: 结束日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    start_time: Required[int]
    end_time: Required[int]


class GetCorpStatisticResponse(StatusResponse):
    """获取「客户数据统计」企业汇总数据的返回字段.

    Attributes:
        statistic_list: 统计数据列表。
    """

    statistic_list: JSONValue = Field(None, description="统计数据列表")


class GetServicerStatisticBody(TypedDict, total=False):
    """获取「客户数据统计」接待人员明细数据的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        servicer_user_id: 接待人员的userid。第三方应用为密文userid，即open_userid，协议字段 servicer_userid。
        start_time: 起始日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
        end_time: 结束日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    servicer_user_id: Annotated[str, Field(alias="servicer_userid")]
    start_time: Required[int]
    end_time: Required[int]


class GetServicerStatisticResponse(StatusResponse):
    """获取「客户数据统计」接待人员明细数据的返回字段.

    Attributes:
        statistic_list: 统计数据列表。
    """

    statistic_list: JSONValue = Field(None, description="统计数据列表")


class GetStatisticBody(TypedDict, total=False):
    """获取客服数据统计的 JSON 业务字段.

    Attributes:
        start_time: 起始日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
        end_time: 结束日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
    """

    start_time: Required[int]
    end_time: Required[int]


class GetStatisticResponse(StatusResponse):
    """获取客服数据统计的返回字段.

    Attributes:
        statistic_list: 统计数据列表。
    """

    statistic_list: JSONValue = Field(None, description="统计数据列表")


class RecallMsgBody(TypedDict, total=False):
    """撤回消息的 JSON 业务字段.

    Attributes:
        msg_id: 需要撤回的消息msgid，协议字段 msgid，必填。
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]
    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]


class SendMsgOnEventBody(TypedDict, total=False):
    """发送欢迎语等事件响应消息的 JSON 业务字段.

    Attributes:
        code: 事件响应消息对应的code。**通过事件回调下发，仅可使用一次。**，必填。
        msg_id: 消息ID。如果请求参数指定了msgid，则原样返回，否则系统自动生成并返回。不多于32字节字符串取值范围(正则表达式)：[0-9a-zA-Z_-]*，协议字段 msgid。
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype，必填。
        text: 文本消息。
        msg_menu: 菜单消息，协议字段 msgmenu。
    """

    code: Required[str]
    msg_id: Annotated[str, Field(alias="msgid")]
    msg_type: Required[Annotated[str, Field(alias="msgtype")]]
    text: JSONObject
    msg_menu: Annotated[JSONObject, Field(alias="msgmenu")]


class SendMsgOnEventResponse(StatusResponse):
    """发送欢迎语等事件响应消息的返回字段.

    Attributes:
        msg_id: 消息ID，协议字段 msgid。
    """

    msg_id: Optional[str] = Field(None, alias="msgid", description="消息ID")


class SendMsgResponse(StatusResponse):
    """发送消息的返回字段.

    Attributes:
        msg_id: 消息ID，协议字段 msgid。
    """

    msg_id: Optional[str] = Field(None, alias="msgid", description="消息ID")


class SyncMsgBody(TypedDict, total=False):
    """接收消息和事件的 JSON 业务字段.

    Attributes:
        cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。不多于64字节。
        token: 回调事件返回的`token`字段，10分钟内有效；可不填，如果不填接口有严格的频率限制。不多于128字节。
        limit: 期望请求的数据量，默认值和最大值都为1000。注意：可能会出现返回条数少于limit的情况，需结合返回的`has_more`字段判断是否继续请求。
        voice_format: 语音消息类型，0-Amr 1-Silk，默认0。可通过该参数控制返回的语音格式。
        open_kf_id: 指定拉取某个客服账号的消息，否则默认返回所有客服账号的消息，协议字段 open_kfid。
    """

    cursor: str
    token: str
    limit: int
    voice_format: int
    open_kf_id: Annotated[str, Field(alias="open_kfid")]


class SyncMsgResponse(StatusResponse):
    """接收消息和事件的返回字段.

    Attributes:
        next_cursor: 下次调用带上该值，则从当前的位置继续往后拉，以实现增量拉取。
        has_more: 是否还有更多数据。
        msg_list: 消息列表。
    """

    next_cursor: Optional[str] = Field(
        None, description="下次调用带上该值，则从当前的位置继续往后拉，以实现增量拉取"
    )
    has_more: Optional[int] = Field(None, description="是否还有更多数据")
    msg_list: Optional[list[JSONObject]] = Field(None, description="消息列表")


class SendMsgBody(TypedDict, total=False):
    """客服消息的顶层请求字段.

    Attributes:
        to_user: 指定接收消息的客户UserID，协议字段 touser。
        open_kf_id: 指定发送消息的客服账号ID，协议字段 open_kfid。
        msg_id: 指定消息ID，协议字段 msgid。
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype。
        text: 文本消息。
        image: 图片消息。
        voice: 语音消息。
        video: 视频消息。
        file: 文件消息。
        link: 链接消息。
        mini_program: 小程序消息，协议字段 miniprogram。
        msg_menu: 菜单消息，协议字段 msgmenu。
        location: 地理位置消息。
        business_card: 名片消息。
        ca_link: 获客链接消息。
    """

    to_user: Annotated[str, Field(alias="touser")]
    open_kf_id: Annotated[str, Field(alias="open_kfid")]
    msg_id: Annotated[str, Field(alias="msgid")]
    msg_type: Annotated[str, Field(alias="msgtype")]
    text: JSONObject
    image: JSONObject
    voice: JSONObject
    video: JSONObject
    file: JSONObject
    link: JSONObject
    mini_program: Annotated[JSONObject, Field(alias="miniprogram")]
    msg_menu: Annotated[JSONObject, Field(alias="msgmenu")]
    location: JSONObject
    business_card: JSONObject
    ca_link: JSONObject
