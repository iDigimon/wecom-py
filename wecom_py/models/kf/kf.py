"""企业微信 kf.kf 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONObject, JSONValue, RequestFields, UInt32
from ...core.models import StatusResponse as StatusResponse
from ..message_content import MediaMessage


class ServiceText(RequestFields, total=False):
    """客服文本内容.

    Attributes:
        content: 必填。发送给客户的文本。
    """

    content: Required[str]


class ServiceLink(RequestFields, total=False):
    """客服链接消息.

    Attributes:
        title: 链接标题。
        desc: 链接摘要。
        url: 跳转链接。
        thumb_media_id: 封面图片素材标识。
    """

    title: str
    desc: str
    url: str
    thumb_media_id: str


class ServiceMiniProgram(RequestFields, total=False):
    """客服小程序卡片.

    Attributes:
        appid: 小程序标识。
        title: 卡片标题。
        thumb_media_id: 封面素材标识。
        pagepath: 小程序页面路径。
    """

    appid: str
    title: str
    thumb_media_id: str
    pagepath: str


class MenuContent(RequestFields, total=False):
    """菜单项的内容.

    Attributes:
        content: 展示文本。
        id: 点击事件返回的标识。
        url: 跳转地址。
        appid: 小程序标识。
        pagepath: 小程序路径。
        no_newline: 是否取消末尾换行。
    """

    content: str
    id: str
    url: str
    appid: str
    pagepath: str
    no_newline: BinaryFlag


class MenuEntry(RequestFields, total=False):
    """客服消息菜单项.

    Attributes:
        type: 菜单行为。
        click: 点击回调。
        view: 网页跳转。
        miniprogram: 打开小程序。
        text: 纯文本。
    """

    type: Literal["click", "view", "miniprogram", "text"]
    click: MenuContent
    view: MenuContent
    miniprogram: MenuContent
    text: MenuContent


class ServiceMenu(RequestFields, total=False):
    """客服菜单消息.

    Attributes:
        head_content: 菜单前的文本。
        list: 菜单项列表。
        tail_content: 菜单后的文本。
    """

    head_content: str
    list: list[MenuEntry]
    tail_content: str


class ServiceLocation(RequestFields, total=False):
    """客服地理位置消息.

    Attributes:
        name: 地点名称。
        address: 详细地址。
        latitude: 纬度，范围为负90至90度。
        longitude: 经度，范围为负180至180度。
    """

    name: str
    address: str
    latitude: float
    longitude: float


class BusinessCard(RequestFields, total=False):
    """客服成员名片.

    Attributes:
        userid: 名片所属成员的 UserID。
    """

    userid: str


class AcquisitionLink(RequestFields, total=False):
    """客服获客链接.

    Attributes:
        link_url: 获客链接的地址。
    """

    link_url: str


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
    start_time: Required[UInt32]
    end_time: Required[UInt32]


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
    start_time: Required[UInt32]
    end_time: Required[UInt32]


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

    start_time: Required[UInt32]
    end_time: Required[UInt32]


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
        code: 事件响应消息对应的code。通过事件回调下发，仅可使用一次。，必填。
        msg_id: 消息ID。如果请求参数指定了msgid，则原样返回，否则系统自动生成并返回。不多于32字节字符串取值范围(正则表达式)：[0-9a-zA-Z_-]*，协议字段 msgid。
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype，必填。
        text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
        msg_menu: msg_type 为 "msgmenu" 时必填。客服菜单，协议字段 msgmenu。
    """

    code: Required[str]
    msg_id: Annotated[str, Field(alias="msgid")]
    msg_type: Required[Annotated[Literal["text", "msgmenu"], Field(alias="msgtype")]]
    text: ServiceText
    msg_menu: Annotated[ServiceMenu, Field(alias="msgmenu")]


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
    limit: Annotated[int, Field(ge=0, le=1000)]
    voice_format: BinaryFlag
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
        text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
        image: msg_type 为 "image" 时必填。图片素材。
        voice: msg_type 为 "voice" 时必填。语音素材。
        video: msg_type 为 "video" 时必填。视频素材及说明。
        file: msg_type 为 "file" 时必填。文件素材。
        link: msg_type 为 "link" 时必填。链接。
        mini_program: msg_type 为 "miniprogram" 时必填。小程序卡片，协议字段 miniprogram。
        msg_menu: msg_type 为 "msgmenu" 时必填。客服菜单，协议字段 msgmenu。
        location: msg_type 为 "location" 时必填。地理位置。
        business_card: msg_type 为 "business_card" 时必填。成员名片。
        ca_link: msg_type 为 "ca_link" 时必填。获客链接。
    """

    to_user: Required[Annotated[str, Field(alias="touser")]]
    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    msg_id: Annotated[str, Field(alias="msgid")]
    msg_type: Required[
        Annotated[
            Literal[
                "text",
                "image",
                "voice",
                "video",
                "file",
                "link",
                "miniprogram",
                "msgmenu",
                "location",
                "business_card",
                "ca_link",
            ],
            Field(alias="msgtype"),
        ]
    ]
    text: ServiceText
    image: MediaMessage
    voice: MediaMessage
    video: MediaMessage
    file: MediaMessage
    link: ServiceLink
    mini_program: Annotated[ServiceMiniProgram, Field(alias="miniprogram")]
    msg_menu: Annotated[ServiceMenu, Field(alias="msgmenu")]
    location: ServiceLocation
    business_card: BusinessCard
    ca_link: AcquisitionLink
