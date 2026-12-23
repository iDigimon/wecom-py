"""企业微信 school.school 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONValue
from ...core.models import StatusResponse as StatusResponse


class GetChatCreateModeResponse(StatusResponse):
    """获取创建方式的返回字段.

    Attributes:
        create_mode: 创建模式取值范围：&#160;&#160;&#160;&#160;0 - 自动创建&#160;&#160;&#160;&#160;1 - 手动创建。
    """

    create_mode: JSONValue = Field(
        None,
        description="创建模式取值范围：&#160;&#160;&#160;&#160;0 - 自动创建&#160;&#160;&#160;&#160;1 - 手动创建",
    )


class GetPaymentResultBody(TypedDict, total=False):
    """获取学生付款结果的 JSON 业务字段.

    Attributes:
        payment_id: 收款项目id，由jssdk的 或者小程序的返回，必填。
    """

    payment_id: Required[str]


class GetPaymentResultResponse(StatusResponse):
    """获取学生付款结果的返回字段.

    Attributes:
        project_name: 缴费项目名称。
        amount: 交易金额信息。
        payment_result: 学生付款信息列表，详情见PayInfo说明。
    """

    project_name: JSONValue = Field(None, description="project_name")
    amount: JSONValue = Field(None, description="amount")
    payment_result: JSONValue = Field(
        None, description="学生付款信息列表，详情见PayInfo说明"
    )


class GetTeacherViewModeResponse(StatusResponse):
    """获取「老师可查看班级」的模式的返回字段.

    Attributes:
        view_mode: 查看模式, 1-全部班级, 2-仅负责范围内的班级。
    """

    view_mode: JSONValue = Field(
        None, description="查看模式, 1-全部班级, 2-仅负责范围内的班级"
    )


class GetTradeBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段.

    Attributes:
        payment_id: 发起班级收款时返回的收款项目 ID，必填。
        trade_no: 查询学生付款结果时返回的订单号，必填。
    """

    payment_id: Required[str]
    trade_no: Required[str]


class GetTradeResponse(StatusResponse):
    """获取订单详情的返回字段.

    Attributes:
        transaction_id: 微信交易单号。
        pay_time: 交易时间。
    """

    transaction_id: JSONValue = Field(None, description="微信交易单号")
    pay_time: JSONValue = Field(None, description="交易时间")


class GetUserInfoResponse(StatusResponse):
    """获取家校访问用户身份的返回字段.

    Attributes:
        device_id: 手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)，协议字段 DeviceId。
        parent_user_id: 家校通讯录里家长的userid，协议字段 parent_userid。
        student_user_id: 家校通讯录里的学生账号，协议字段 student_userid。
    """

    device_id: JSONValue = Field(
        None,
        alias="DeviceId",
        description="手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)",
    )
    parent_user_id: JSONValue = Field(
        None, alias="parent_userid", description="家校通讯录里家长的userid"
    )
    student_user_id: Optional[str] = Field(
        None, alias="student_userid", description="家校通讯录里的学生账号"
    )


class SetArchSyncModeBody(TypedDict, total=False):
    """设置家校通讯录自动同步模式的 JSON 业务字段.

    Attributes:
        arch_sync_mode: 家校通讯录同步模式：1-禁止将标签同步至家校通讯录，2-禁止将家校通讯录同步至标签，3-禁止家校通讯录和标签相互同步，必填。
    """

    arch_sync_mode: Required[IntOption[Literal[1, 2, 3]]]


class SetChatCreateModeBody(TypedDict, total=False):
    """设置创建方式的 JSON 业务字段.

    Attributes:
        create_mode: 班级群的创建方式，必填。
    """

    create_mode: Required[int]


class SetParentVisibleAgentBody(TypedDict, total=False):
    """设置家长可使用的应用的 JSON 业务字段.

    Attributes:
        agent_ids: 应用id列表，目前仅支持设置有家校沟通权限的第三方应用。包括小程序应用以及有设置主页的网页应用，协议字段 agentids，必填。
        parent_visible: true为设置为家长可见，false为取消设置可见。只将agentids列表中的应用加入或者移除可见范围。不在agentids列表中的应用保持原设置，必填。
    """

    agent_ids: Required[Annotated[list[int], Field(alias="agentids")]]
    parent_visible: Required[bool]


class SetParentVisibleAgentResponse(StatusResponse):
    """设置家长可使用的应用的返回字段.

    Attributes:
        invalid_agent_ids: 不合法的agentid列表，包含不存在的agentid、不符合设置规则的agentid以及无权限设置的agentid，协议字段 invalid_agentids。
    """

    invalid_agent_ids: JSONValue = Field(
        None,
        alias="invalid_agentids",
        description="不合法的agentid列表，包含不存在的agentid、不符合设置规则的agentid以及无权限设置的agentid",
    )


class SetTeacherViewModeBody(TypedDict, total=False):
    """设置「老师可查看班级」的模式的 JSON 业务字段.

    Attributes:
        view_mode: 查看模式, 1-全部班级, 2-仅负责范围内的班级，必填。
    """

    view_mode: Required[IntOption[Literal[1, 2]]]


class SetUpgradeInfoBody(TypedDict, total=False):
    """修改自动升年级的配置的 JSON 业务字段.

    Attributes:
        upgrade_time: 自动升年级的时间，该时间戳只有月和日有效，不传则默认为传0，代表的1月1号。
        upgrade_switch: 开启或关闭自动升年级。0：表示关闭，1：表示开启，不传默认关闭，传所有非1的值也视为关闭。
    """

    upgrade_time: int
    upgrade_switch: int


class SetUpgradeInfoResponse(StatusResponse):
    """修改自动升年级的配置的返回字段.

    Attributes:
        next_upgrade_time: 下次升级的时间，只有年月日有效，如果该学校今年已经升过年级，那本参数会给明年对应日期的时间戳。
    """

    next_upgrade_time: JSONValue = Field(
        None,
        description="下次升级的时间，只有年月日有效，如果该学校今年已经升过年级，那本参数会给明年对应日期的时间戳",
    )
