"""企业微信 external_contact.message 数据模型."""

from typing import Annotated, Literal

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONValue,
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

    invalid_parent_user_id: JSONValue = Field(
        None, alias="invalid_parent_userid", description="invalid_parent_userid"
    )
    invalid_student_user_id: JSONValue = Field(
        None, alias="invalid_student_userid", description="invalid_student_userid"
    )
    invalid_party: JSONValue = Field(None, description="invalid_party")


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
