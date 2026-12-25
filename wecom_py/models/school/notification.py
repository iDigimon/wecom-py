"""学校通知、关注模式与家长名单的数据模型."""

from typing import Annotated, Literal, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)
from ..message_content import (
    MaterialNews,
    MediaMessage,
    NewsMessage,
    TextMessage,
    VideoMessage,
)


class AddPendingSubsciberBody(TypedDict, total=False):
    """批量导入家长的 JSON 业务字段.

    Attributes:
        pending_info: 每项为一名待导入家长的资料对象，按协议原名填写，每次最多 1000 项，必填。
    """

    pending_info: Required[list[JSONObject]]


class AddPendingSubsciberResponse(StatusResponse):
    """批量导入家长的返回字段.

    Attributes:
        fail_list: 失败记录, 每个失败记录也会返回errcode以及errmsg。
    """

    fail_list: Optional[list[JSONObject]] = Field(
        None, description="失败记录, 每个失败记录也会返回errcode以及errmsg"
    )


class EditSubscriberBody(TypedDict, total=False):
    """编辑已关注「学校通知」的家长的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人userid，协议字段 external_userid，必填。
        tag_id: 默认标签id。
        remark: 外部联系人的默认备注信息，最长为20个字符。
        remark_mobiles: 外部联系人的默认备注手机号。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    tag_id: list[str]
    remark: Annotated[str, Field(max_length=20)]
    remark_mobiles: list[str]


class GetPendingSubsciberBody(TypedDict, total=False):
    """获取家长信息的 JSON 业务字段.

    Attributes:
        foreign_key: 唯一关联家长手机号的自定义标识。同一手机号须使用同一标识，不同号码不能复用，必填。
    """

    foreign_key: Required[str]


class GetPendingSubsciberResponse(StatusResponse):
    """获取家长信息的返回字段.

    Attributes:
        pending_info: 需要导入的信息。
    """

    pending_info: Optional[list[JSONObject]] = Field(None, description="需要导入的信息")


class GetSubscribeModeResponse(StatusResponse):
    """获取关注「学校通知」的模式的返回字段.

    Attributes:
        subscribe_mode: 关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入。
    """

    subscribe_mode: Optional[StrictInt] = Field(
        None, description="关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入"
    )


class GetSubscribeQrCodeResponse(StatusResponse):
    """获取「学校通知」二维码的返回字段.

    Attributes:
        qr_code_big: 1200px的大尺寸二维码，协议字段 qrcode_big。
        qr_code_middle: 430px的中尺寸二维码，协议字段 qrcode_middle。
        qr_code_thumb: 258px的小尺寸二维码，协议字段 qrcode_thumb。
    """

    qr_code_big: Optional[str] = Field(
        None, alias="qrcode_big", description="1200px的大尺寸二维码"
    )
    qr_code_middle: Optional[str] = Field(
        None, alias="qrcode_middle", description="430px的中尺寸二维码"
    )
    qr_code_thumb: Optional[str] = Field(
        None, alias="qrcode_thumb", description="258px的小尺寸二维码"
    )


class ListPendingSubsciberBody(TypedDict, total=False):
    """获取家长列表的 JSON 业务字段.

    Attributes:
        offset: 分页，偏移量，必填。
        limit: 分页，预期请求的数据量，必填。
    """

    offset: Required[int]
    limit: Required[int]


class ListPendingSubsciberResponse(StatusResponse):
    """获取家长列表的返回字段.

    Attributes:
        total: 数据总条数。
        pending_info: 需要导入的信息，一次最多可获取1000条。
    """

    total: Optional[StrictInt] = Field(None, description="数据总条数")
    pending_info: Optional[list[JSONObject]] = Field(
        None, description="需要导入的信息，一次最多可获取1000条"
    )


class ListSubscriberBody(TypedDict, total=False):
    """获取已关注「学校通知」的家长列表的 JSON 业务字段.

    Attributes:
        tag_id: 用于筛选的标签 ID。标签组须先展开为具体标签。
        offset: 分页查询的偏移量，默认为0。
        limit: 分页查询的每页大小，默认为1000条， 最大为10000条，大于10000条则按10000处理。
    """

    tag_id: str
    offset: int
    limit: int


class ListSubscriberResponse(StatusResponse):
    """获取已关注「学校通知」的家长列表的返回字段.

    Attributes:
        external_subscriber: 外部关注者（家长）的信息列表。
    """

    external_subscriber: Optional[list[JSONObject]] = Field(
        None, description="外部关注者（家长）的信息列表"
    )


class RemoveSubscriberBody(TypedDict, total=False):
    """移除已关注「学校通知」的家长的 JSON 业务字段.

    Attributes:
        external_user_id: 需要剔除的外部关注者id列表，最多200个，协议字段 external_userid，必填。
    """

    external_user_id: Required[
        Annotated[list[str], Field(alias="external_userid", max_length=200)]
    ]


class SetSubscribeModeBody(TypedDict, total=False):
    """设置关注「学校通知」的模式的 JSON 业务字段.

    Attributes:
        subscribe_mode: 关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入，必填。
    """

    subscribe_mode: Required[IntOption[Literal[1, 2]]]


class UpdatePendingSubsciberBody(TypedDict, total=False):
    """修改家长信息的 JSON 业务字段.

    Attributes:
        student_name: 学生名字，必填。
        tag_id: 标签id，必填。
        mobile: 手机号，必填。
        relation: 与学生的关系，必填。
    """

    student_name: Required[str]
    tag_id: Required[str]
    mobile: Required[str]
    relation: Required[str]


class PendingSubscriber(TypedDict):
    """Pending Subscriber 字段.

    Attributes:
        student_name: 学生姓名。
        mobile: 联系手机号码。
    """

    student_name: str
    mobile: str


class DelPendingSubsciberBody(TypedDict):
    """Del Pending Subsciber Body 字段.

    Attributes:
        pending_info: 需要导入的信息，最多支持一次导入1000条。
    """

    pending_info: list[PendingSubscriber]


class SchoolMiniProgram(RequestFields, total=False):
    """学校通知中的小程序卡片.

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


class SendResponse(StatusResponse):
    """发送「学校通知」的返回字段.

    Attributes:
        invalid_parent_user_id: 无效的家长标识，协议字段 invalid_parent_userid。
        invalid_student_user_id: 无效的学生标识，协议字段 invalid_student_userid。
        invalid_party: 无效的接收部门标识。
    """

    invalid_parent_user_id: Optional[list[str]] = Field(
        None, alias="invalid_parent_userid", description="invalid_parent_userid"
    )
    invalid_student_user_id: Optional[list[str]] = Field(
        None, alias="invalid_student_userid", description="invalid_student_userid"
    )
    invalid_party: Optional[list[Union[StrictInt, str]]] = Field(
        None, description="invalid_party"
    )


class SendBody(TypedDict, total=False):
    """学校通知的顶层请求字段.

    Attributes:
        recv_scope: 指定发送对象，0表示发送给家长，1表示发送给学生，2表示发送给家长和学生，默认为0。
        to_parent_user_id: 家长 ID 列表，最多 1000 个。recv_scope 为 1 时忽略，协议字段 to_parent_userid。
        to_student_user_id: 学生 ID 列表，最多 1000 个。按 recv_scope 通知学生、家长或双方，协议字段 to_student_userid。
        to_party: 班级 ID 列表，最多 100 个。按 recv_scope 通知班内学生、家长或双方。
        to_all: 1表示字段生效，0表示字段无效。recv_scope为0表示发送给学校的所有家长，recv_scope为1表示发送给学校的所有学生，recv_scope为2表示发送给学校的所有学生和家长，默认为0，协议字段 toall。
        agent_id: 企业应用标识，协议字段 agentid。
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype。
        text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
        image: msg_type 为 "image" 时必填。图片素材。
        voice: msg_type 为 "voice" 时必填。语音素材。
        video: msg_type 为 "video" 时必填。视频素材及说明。
        file: msg_type 为 "file" 时必填。文件素材。
        news: msg_type 为 "news" 时必填。图文列表。
        mp_news: msg_type 为 "mpnews" 时必填。图文素材，协议字段 mpnews。
        mini_program: msg_type 为 "miniprogram" 时必填。小程序卡片，协议字段 miniprogram。
        enable_id_trans: 表示是否开启id转译，0表示否，1表示是，默认0。
        enable_duplicate_check: 表示是否开启重复消息检查，0表示否，1表示是，默认0。
        duplicate_check_interval: 表示是否重复消息检查的时间间隔，默认1800s，最大不超过4小时。
    """

    recv_scope: IntOption[Literal[0, 1, 2]]
    to_parent_user_id: Annotated[
        list[str], Field(alias="to_parent_userid", max_length=1000)
    ]
    to_student_user_id: Annotated[
        list[str], Field(alias="to_student_userid", max_length=1000)
    ]
    to_party: Annotated[list[int], Field(max_length=100)]
    to_all: Annotated[BinaryFlag, Field(alias="toall")]
    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    msg_type: Required[
        Annotated[
            Literal[
                "text",
                "image",
                "voice",
                "video",
                "file",
                "news",
                "mpnews",
                "miniprogram",
            ],
            Field(alias="msgtype"),
        ]
    ]
    text: TextMessage
    image: MediaMessage
    voice: MediaMessage
    video: VideoMessage
    file: MediaMessage
    news: NewsMessage
    mp_news: Annotated[MaterialNews, Field(alias="mpnews")]
    mini_program: Annotated[SchoolMiniProgram, Field(alias="miniprogram")]
    enable_id_trans: BinaryFlag
    enable_duplicate_check: BinaryFlag
    duplicate_check_interval: int
