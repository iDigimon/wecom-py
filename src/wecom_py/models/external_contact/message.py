"""企业微信 external_contact.message 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import TypedDict

from ...core.models import JSONObject, JSONValue, StatusResponse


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
        to_parent_user_id: ，recv_scope为0或2表示发送给对应的家长，recv_scope为1忽略，（最多支持1000个），协议字段 to_parent_userid。
        to_student_user_id: ，recv_scope为0表示发送给学生的所有家长，recv_scope为1表示发送给学生，recv_scope为2表示发送给学生和学生的所有家长（最多支持1000个），协议字段 to_student_userid。
        to_party: ，recv_scope为0表示发送给班级的所有家长，recv_scope为1表示发送给班级的所有学生，recv_scope为2表示发送给班级的所有学生和家长（最多支持100个）。
        to_all: 1表示字段生效，0表示字段无效。recv_scope为0表示发送给学校的所有家长，recv_scope为1表示发送给学校的所有学生，recv_scope为2表示发送给学校的所有学生和家长，默认为0，协议字段 toall。
        agent_id: 企业应用标识，协议字段 agentid。
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype。
        text: 文本消息内容。
        image: 图片消息内容。
        voice: 语音消息内容。
        video: 视频消息内容。
        file: 文件消息内容。
        news: 图文消息条目。
        mp_news: 图文素材消息内容，协议字段 mpnews。
        mini_program: 小程序消息内容，协议字段 miniprogram。
        enable_id_trans: 表示是否开启id转译，0表示否，1表示是，默认0。
        enable_duplicate_check: 表示是否开启重复消息检查，0表示否，1表示是，默认0。
        duplicate_check_interval: 表示是否重复消息检查的时间间隔，默认1800s，最大不超过4小时。
    """

    recv_scope: int
    to_parent_user_id: Annotated[list[str], Field(alias="to_parent_userid")]
    to_student_user_id: Annotated[list[str], Field(alias="to_student_userid")]
    to_party: list[int]
    to_all: Annotated[int, Field(alias="toall")]
    agent_id: Annotated[int, Field(alias="agentid")]
    msg_type: Annotated[str, Field(alias="msgtype")]
    text: JSONObject
    image: JSONObject
    voice: JSONObject
    video: JSONObject
    file: JSONObject
    news: JSONObject
    mp_news: Annotated[JSONObject, Field(alias="mpnews")]
    mini_program: Annotated[JSONObject, Field(alias="miniprogram")]
    enable_id_trans: int
    enable_duplicate_check: int
    duplicate_check_interval: int
