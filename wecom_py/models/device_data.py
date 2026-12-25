"""企业微信 device_data 数据模型."""

from typing import Annotated, Literal, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import IntOption, JSONObject, RequestFields, UInt32
from ..core.models import StatusResponse as StatusResponse


class AccessUser(RequestFields, total=False):
    """门禁规则中的用户.

    Attributes:
        open_userid: 设备用户标识。
        user_type: 用户类型。
    """

    open_userid: str
    user_type: int


class AccessRule(RequestFields, total=False):
    """门禁通行权限.

    Attributes:
        rule_list: 规则标识列表。
        effect_open_userid_list: 规则生效的用户。
    """

    rule_list: list[str]
    effect_open_userid_list: list[AccessUser]


class AddAccessControlRuleBody(TypedDict, total=False):
    """写入门禁通行规则的 JSON 业务字段.

    Attributes:
        device_sn_list: 设备SN列表，必填。
        rule_name: 门禁规则名称，必填。
        pass_rule: 门禁规则。
        remote_pass_rule: 远程开门规则，远程开门规则列表，object内各字段含义与 pass_rule_list相同。
    """

    device_sn_list: Required[list[str]]
    rule_name: Required[str]
    pass_rule: AccessRule
    remote_pass_rule: AccessRule


class AddAccessControlRuleResponse(StatusResponse):
    """写入门禁通行规则的返回字段.

    Attributes:
        rule_id: 写入门禁规则成功后返回本条规则的rule_id。
        invalid_list: 非法的open_userid列表，errcode不为0时此字段有效。
    """

    rule_id: Optional[Union[StrictInt, str]] = Field(
        None, description="写入门禁规则成功后返回本条规则的rule_id"
    )
    invalid_list: Optional[list[str]] = Field(
        None, description="非法的open_userid列表，errcode不为0时此字段有效"
    )


class DelAccessControlRuleBody(TypedDict, total=False):
    """删除门禁通行规则的 JSON 业务字段.

    Attributes:
        rule_id: 企业微信返回的rule_id，门禁规则的标识id，必填。
    """

    rule_id: Required[str]


class GetAccessControlDataBody(TypedDict, total=False):
    """获取门禁通行原始数据的 JSON 业务字段.

    Attributes:
        user_type: 成员类型，0-企业成员，2-学生，必填。
        begin_time: 表示设备上传记录的开始时间戳，必填。
        end_time: 表示设备上传记录的结束时间戳，时间跨度不超过一个月，必填。
        data_filter_type: 门禁通行数据筛选条件，1-按设备sn进行筛选，该条件下device_sn_list必填；2-按成员openuserid进行筛选，该条件下open_userid_list必填，必填。
        device_sn_list: 门禁设备SN列表，最多传入100个。
        open_user_id_list: 成员openuserid列表，最多传入100个，须在应用可见范围，否则忽略，协议字段 open_userid_list。
        cursor: 分页查询游标，上一次调用时返回的next_cursor，初次调用可以不填。调用方需保证cursor的正确性。
        limit: 分页查询限制，最多可返回limit条数据，不填默认200，最多500。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    user_type: Required[IntOption[Literal[0, 2]]]
    begin_time: Required[UInt32]
    end_time: Required[UInt32]
    data_filter_type: Required[IntOption[Literal[1, 2]]]
    device_sn_list: Annotated[list[str], Field(max_length=100)]
    open_user_id_list: Annotated[
        list[str], Field(alias="open_userid_list", max_length=100)
    ]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=500)]
    agent_id: Annotated[UInt32, Field(alias="agentid")]


class GetAccessControlDataResponse(StatusResponse):
    """获取门禁通行原始数据的返回字段.

    Attributes:
        access_control_data: 门禁通行数据，协议字段 accesscontrol_data。
        next_cursor: 分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor。
    """

    access_control_data: Optional[JSONObject] = Field(
        None, alias="accesscontrol_data", description="门禁通行数据"
    )
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor",
    )


class GetAccessControlRuleBody(TypedDict, total=False):
    """读取门禁通行规则的 JSON 业务字段.

    Attributes:
        device_sn: 打卡设备SN，必填。
    """

    device_sn: Required[str]


class GetAccessControlRuleResponse(StatusResponse):
    """读取门禁通行规则的返回字段.

    Attributes:
        pass_rule: 门禁规则列表。
        remote_pass_rule: 远程开门规则列表，object内各字段含义与 pass_rule_list相同。
    """

    pass_rule: Optional[JSONObject] = Field(None, description="门禁规则列表")
    remote_pass_rule: Optional[JSONObject] = Field(
        None, description="远程开门规则列表，object内各字段含义与 pass_rule_list相同"
    )


class GetAuthInfoBody(TypedDict, total=False):
    """获取硬件授权结果的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid。
    """

    agent_id: Annotated[UInt32, Field(alias="agentid")]


class GetAuthInfoResponse(StatusResponse):
    """获取硬件授权结果的返回字段.

    Attributes:
        device_list: 授权读取数据的设备列表。
    """

    device_list: Optional[JSONObject] = Field(
        None, description="授权读取数据的设备列表"
    )


class GetCheckInDataBody(TypedDict, total=False):
    """获取考勤打卡原始数据的 JSON 业务字段.

    Attributes:
        user_type: 成员类型，0-企业成员，2-学生，必填。
        begin_time: 表示设备上传记录的开始时间戳，必填。
        end_time: 表示设备上传记录的结束时间戳，时间跨度不超过一个月，必填。
        data_filter_type: 打卡数据筛选方式，1 按设备，2 按成员，必填。
        device_sn_list: 打卡设备SN列表，最多传入100个。
        cursor: 分页查询游标，上一次调用时返回的next_cursor，初次调用可以不填。调用方需保证cursor的正确性。
        limit: 分页查询限制，最多可返回limit条数据，不填默认200，最多500。
        agent_id: 企业应用标识，协议字段 agentid。
        open_user_id_list: 按成员筛选时必填，最多 100 个成员，协议字段 open_userid_list。
    """

    user_type: Required[IntOption[Literal[0, 2]]]
    begin_time: Required[UInt32]
    end_time: Required[UInt32]
    data_filter_type: Required[IntOption[Literal[1, 2]]]
    device_sn_list: Annotated[list[str], Field(max_length=100)]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=500)]
    agent_id: Annotated[UInt32, Field(alias="agentid")]
    open_user_id_list: Annotated[
        list[str], Field(alias="open_userid_list", max_length=100)
    ]


class GetCheckInDataResponse(StatusResponse):
    """获取考勤打卡原始数据的返回字段.

    Attributes:
        check_in_data: 打卡数据，协议字段 checkindata。
        next_cursor: 分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor。
    """

    check_in_data: Optional[JSONObject] = Field(
        None, alias="checkindata", description="打卡数据"
    )
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor",
    )


class GetTemperatureDataBody(TypedDict, total=False):
    """获取温度检测原始数据的 JSON 业务字段.

    Attributes:
        user_type: 成员类型，0-企业成员，2-学生，必填。
        begin_time: 表示设备上传记录的开始时间戳，必填。
        end_time: 表示设备上传记录的结束时间戳，时间跨度不超过一个月，必填。
        data_filter_type: 温度检测数据筛选条件，1-按设备sn进行筛选，该条件下device_sn_list必填；2-按成员openuserid进行筛选，该条件下open_userid_list必填，必填。
        device_sn_list: 温度检测设备SN列表，最多传入100个。
        open_user_id_list: 成员openuserid列表，最多传入100个，须在应用可见范围，否则忽略，协议字段 open_userid_list。
        cursor: 分页查询游标，上一次调用时返回的next_cursor，初次调用可以不填。调用方需保证cursor的正确性。
        limit: 分页查询限制，最多可返回limit条数据，不填默认200，最多500。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    user_type: Required[IntOption[Literal[0, 2]]]
    begin_time: Required[UInt32]
    end_time: Required[UInt32]
    data_filter_type: Required[IntOption[Literal[1, 2]]]
    device_sn_list: Annotated[list[str], Field(max_length=100)]
    open_user_id_list: Annotated[
        list[str], Field(alias="open_userid_list", max_length=100)
    ]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=500)]
    agent_id: Annotated[UInt32, Field(alias="agentid")]


class GetTemperatureDataResponse(StatusResponse):
    """获取温度检测原始数据的返回字段.

    Attributes:
        temperature_data: 测温检测数据。
        next_cursor: 分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor。
    """

    temperature_data: Optional[JSONObject] = Field(None, description="测温检测数据")
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，用于实现分页拉取，拉取下一页数据时需将前一页next_cursor填入请求cursor",
    )


class ModAccessControlRuleBody(TypedDict, total=False):
    """修改门禁通行规则的 JSON 业务字段.

    Attributes:
        rule_id: 企业微信返回的rule_id，门禁规则的标识id，必填。
        device_sn_list: 设备SN列表，必填。
        rule_name: 门禁规则名称，必填。
        pass_rule: 门禁规则。
        remote_pass_rule: 远程开门规则，远程开门规则列表，object内各字段含义与 pass_rule_list相同。
    """

    rule_id: Required[str]
    device_sn_list: Required[list[str]]
    rule_name: Required[str]
    pass_rule: AccessRule
    remote_pass_rule: AccessRule


class ModAccessControlRuleResponse(StatusResponse):
    """修改门禁通行规则的返回字段.

    Attributes:
        invalid_list: 非法的open_userid列表，errcode不为0时此字段有效。
    """

    invalid_list: Optional[list[str]] = Field(
        None, description="非法的open_userid列表，errcode不为0时此字段有效"
    )
