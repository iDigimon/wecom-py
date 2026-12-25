"""服务商家校应用配置及用户身份的数据模型."""

from typing import Literal, Optional

from pydantic import Field
from typing_extensions import TypedDict

from ...core.models import BinaryFlag, IntOption, JSONObject, StatusResponse


class GetUserInfo3rdResponse(StatusResponse):
    """获取家校访问用户身份的返回字段.

    Attributes:
        parents: 家长列表。
        students: 学生所在学校和账号列表。
        device_id: 移动端设备号，协议字段 DeviceId。
    """

    parents: Optional[list[JSONObject]] = Field(None, description="家长列表")
    students: Optional[list[JSONObject]] = Field(
        None, description="学生所在学校和账号列表"
    )
    device_id: Optional[str] = Field(None, alias="DeviceId", description="移动端设备号")


class SetSchoolConfigBody(TypedDict, total=False):
    """设置企业相关配置的 JSON 业务字段.

    Attributes:
        follow_type: 是否可以扫码填写资料加入 2：关闭 1：打开。
        auto_subscribe: 家长是否静默关注，默认为false。
        close_hongbao_invite: 是否关闭邀请红包，默认为false。
        chat_create_mode: 班级群创建方式，目前支持“自动创建”或“手动创建”两种方式，取值范围： 0：自动创建，1：手动创建， 默认为0。
        manual_edit: 是否允许手工编辑通讯录，默认为false。
    """

    follow_type: IntOption[Literal[1, 2]]
    auto_subscribe: bool
    close_hongbao_invite: bool
    chat_create_mode: BinaryFlag
    manual_edit: bool
