"""收集表及其答卷的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, RequestFields, StatusResponse, UInt64


class FormOption(RequestFields, total=False):
    """收集表备选项.

    Attributes:
        key: 选项编号。
        value: 显示文字。
        status: 选项状态。
    """

    key: int
    value: str
    status: int


class FormQuestion(RequestFields, total=False):
    """收集表问题.

    Attributes:
        question_id: 问题编号。
        title: 问题标题。
        pos: 排列位置。
        status: 问题状态。
        reply_type: 回答类型。
        must_reply: 是否必答。
        note: 补充说明。
        option_item: 选择题选项。
        question_extend_setting: 随题型变化的扩展配置。
    """

    question_id: int
    title: str
    pos: int
    status: int
    reply_type: int
    must_reply: bool
    note: str
    option_item: list[FormOption]
    question_extend_setting: JSONObject


class FormQuestions(RequestFields, total=False):
    """收集表问卷.

    Attributes:
        items: 必填。问题列表。
    """

    items: Required[list[FormQuestion]]


class FormRange(RequestFields, total=False):
    """收集表人员范围.

    Attributes:
        userids: 成员 UserID 列表。
        departmentids: 部门标识列表。
    """

    userids: list[str]
    departmentids: list[int]


class RepeatForm(RequestFields, total=False):
    """定时重复收集.

    Attributes:
        enable: 启用定时收集。
        week_flag: 星期掩码。
        remind_time: 提醒时刻。
        repeat_type: 重复周期。
        skip_holiday: 跳过节假日。
        day_of_month: 每月的日期。
        fork_finish_type: 单次收集结束方式。
    """

    enable: bool
    week_flag: int
    remind_time: int
    repeat_type: int
    skip_holiday: bool
    day_of_month: int
    fork_finish_type: int


class FormSettings(RequestFields, total=False):
    """收集表填写设置.

    Attributes:
        fill_out_auth: 0 所有人，1 指定成员或部门，4 家校范围。
        fill_in_range: 可填写对象。
        setting_manager_range: 管理员。
        timed_repeat_info: 重复收集设置。
        allow_multi_fill: 允许重复提交。
        timed_finish: 截止时间戳。
        can_anonymous: 允许匿名填写。
        can_notify_submit: 提交时通知。
    """

    fill_out_auth: IntOption[Literal[0, 1, 4]]
    fill_in_range: FormRange
    setting_manager_range: FormRange
    timed_repeat_info: RepeatForm
    allow_multi_fill: bool
    timed_finish: int
    can_anonymous: bool
    can_notify_submit: bool


class FormInfo(RequestFields, total=False):
    """收集表内容.

    Attributes:
        form_title: 收集表标题，创建时必填。
        form_desc: 说明。
        form_header: 表头。
        form_question: 题目集合，创建时必填。
        form_setting: 填写权限和截止条件。
    """

    form_title: str
    form_desc: str
    form_header: str
    form_question: FormQuestions
    form_setting: FormSettings


class CreateFormBody(TypedDict, total=False):
    """创建收集表的 JSON 业务字段.

    Attributes:
        space_id: 空间spaceid，协议字段 spaceid。
        father_id: 父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。
        form_info: 收集表信息，必填。
    """

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    form_info: Required[FormInfo]


class CreateFormResponse(StatusResponse):
    """创建收集表的返回字段.

    Attributes:
        form_id: 收集表id，协议字段 formid。
    """

    form_id: Optional[str] = Field(None, alias="formid", description="收集表id")


class GetFormAnswerBody(TypedDict, total=False):
    """读取收集表答案的 JSON 业务字段.

    Attributes:
        repeated_id: 操作的收集表周期id，必填。
        answer_ids: 需要拉取的答案列表，批次大小最大100，必填。
    """

    repeated_id: Required[str]
    answer_ids: Required[Annotated[list[int], Field(max_length=100)]]


class GetFormAnswerResponse(StatusResponse):
    """读取收集表答案的返回字段.

    Attributes:
        answer: 答案。
    """

    answer: Optional[JSONObject] = Field(None, description="答案")


class GetFormInfoBody(TypedDict, total=False):
    """获取收集表信息的 JSON 业务字段.

    Attributes:
        form_id: 操作的收集表ID，协议字段 formid，必填。
    """

    form_id: Required[Annotated[str, Field(alias="formid")]]


class GetFormInfoResponse(StatusResponse):
    """获取收集表信息的返回字段.

    Attributes:
        form_info: 收集表信息。
    """

    form_info: Optional[JSONObject] = Field(None, description="收集表信息")


class GetFormStatisticBody(TypedDict, total=False):
    """收集表的统计信息查询的 JSON 业务字段.

    Attributes:
        repeated_id: 操作的收集表的repeated_id,来源于get_form_info的返回，必填。
        req_type: 请求类型 1:只获取统计结果 2:获取已提交列表 3:获取未提交列表，必填。
        start_time: 仅 req_type 为 2 时与 end_time 一起传入，从起始日期的零时开始筛选。
        end_time: 仅 req_type 为 2 时与 start_time 一起传入，筛选至结束日期的 23:59:59。
        limit: 分页拉取时批次大小，最大10000。
        cursor: 分页拉取的游标，首次不传。
    """

    repeated_id: Required[str]
    req_type: Required[IntOption[Literal[1, 2, 3]]]
    start_time: UInt64
    end_time: UInt64
    limit: Annotated[int, Field(ge=0, le=10000)]
    cursor: UInt64


class GetFormStatisticResponse(StatusResponse):
    """收集表的统计信息查询的返回字段.

    Attributes:
        fill_cnt: 已填写次数。
        fill_user_cnt: 已填写人数。
        unfill_user_cnt: 未填写人数。
        submit_users: 已填写成员列表。
        unfill_users: 未填写成员列表。
        has_more: 是否还有更多成员。
        cursor: 下一页查询使用的游标。
    """

    fill_cnt: Optional[int] = Field(None, description="已填写次数")
    fill_user_cnt: Optional[int] = Field(None, description="已填写人数")
    unfill_user_cnt: Optional[int] = Field(None, description="未填写人数")
    submit_users: Optional[list[JSONObject]] = Field(None, description="已填写成员列表")
    unfill_users: Optional[list[JSONObject]] = Field(None, description="未填写成员列表")
    has_more: Optional[bool] = Field(None, description="是否还有更多成员")
    cursor: Optional[int] = Field(None, description="下一页查询使用的游标")


class ModifyFormBody(TypedDict, total=False):
    """编辑收集表的 JSON 业务字段.

    Attributes:
        oper: 操作类型。1：全量修改问题；2：全量修改设置，必填。
        form_id: 收集表id，协议字段 formid，必填。
        form_info: 收集表配置。
    """

    oper: Required[IntOption[Literal[1, 2]]]
    form_id: Required[Annotated[str, Field(alias="formid")]]
    form_info: FormInfo
