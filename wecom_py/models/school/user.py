"""家校用户身份与健康信息的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class GetUserInfoResponse(StatusResponse):
    """获取家校访问用户身份的返回字段.

    Attributes:
        device_id: 手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)，协议字段 DeviceId。
        parent_user_id: 家校通讯录里家长的userid，协议字段 parent_userid。
        student_user_id: 家校通讯录里的学生账号，协议字段 student_userid。
    """

    device_id: Optional[str] = Field(
        None,
        alias="DeviceId",
        description="手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)",
    )
    parent_user_id: Optional[str] = Field(
        None, alias="parent_userid", description="家校通讯录里家长的userid"
    )
    student_user_id: Optional[str] = Field(
        None, alias="student_userid", description="家校通讯录里的学生账号"
    )


class GetHealthQrCodeBody(TypedDict, total=False):
    """获取企业成员健康码的 JSON 业务字段.

    Attributes:
        type: 此处固定填1，必填。
        user_ids: 企业成员的userid列表，协议字段 userids，必填。
    """

    type: Required[int]
    user_ids: Required[Annotated[list[str], Field(alias="userids")]]


class GetHealthQrCodeResponse(StatusResponse):
    """获取企业成员健康码的返回字段.

    Attributes:
        result_list: 二维码列表。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="二维码列表")


class GetResponse(StatusResponse):
    """读取学生或家长的返回字段.

    Attributes:
        user_type: 用户类型:1表示学生，2表示家长。
        student: 学生字段，user_type为1时返回该字段。
        parent: 学生家长，user_type为2时返回该字段。
    """

    user_type: Optional[StrictInt] = Field(
        None, description="用户类型:1表示学生，2表示家长"
    )
    student: Optional[JSONObject] = Field(
        None, description="学生字段，user_type为1时返回该字段"
    )
    parent: Optional[JSONObject] = Field(
        None, description="学生家长，user_type为2时返回该字段"
    )


class GetTeacherCustomizeHealthInfoBody(TypedDict, total=False):
    """获取企业成员健康信息的 JSON 业务字段.

    Attributes:
        date: 具体某天的健康信息，最久只能拉取当前时间起13天前的数据，必填。
        next_key: 上一次调用时返回的next_key，初次调用可以填"0"。
        limit: 每次拉取的数据量，默认值和最大值都为100。
    """

    date: Required[str]
    next_key: str
    limit: Annotated[int, Field(le=100)]


class GetTeacherCustomizeHealthInfoResponse(StatusResponse):
    """获取企业成员健康信息的返回字段.

    Attributes:
        health_infos: 教师填报的健康信息。
        question_templates: 健康信息填报问题模板。
        template_id: 该问题模版的id，可以通过该id判断问题是否有更新。
        ending: 是否结束。
        next_key: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
    """

    health_infos: Optional[list[JSONObject]] = Field(None, description="health_infos")
    question_templates: Optional[list[JSONObject]] = Field(
        None, description="question_templates"
    )
    template_id: Optional[str] = Field(
        None, description="该问题模版的id，可以通过该id判断问题是否有更新"
    )
    ending: Optional[StrictInt] = Field(None, description="是否结束")
    next_key: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
