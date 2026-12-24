"""企业微信 meeting.webinar.enroll 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import IntOption, JSONObject, StatusResponse
from ..participants import Enrollee, EnrollmentId, RegistrationQuestion


class ApproveBody(TypedDict, total=False):
    """审批网络研讨会报名信息的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会 ID，协议字段 meetingid，必填。
        enroll_id_list: 报名 ID 列表，必填。
        action: 1 取消批准并恢复为待审批，2 拒绝，3 批准，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_id_list: Required[list[str]]
    action: Required[IntOption[Literal[1, 2, 3]]]


class ApproveResponse(StatusResponse):
    """审批网络研讨会报名信息的返回字段.

    Attributes:
        handled_count: 成功处理的数量。
    """

    handled_count: Optional[int] = Field(None, description="成功处理的数量")


class DeleteBody(TypedDict, total=False):
    """删除网络研讨会报名信息的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        enroll_id_list: 报名ID列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_id_list: Required[list[EnrollmentId]]


class DeleteResponse(StatusResponse):
    """删除网络研讨会报名信息的返回字段.

    Attributes:
        total_count: 成功删除的报名信息数量。
    """

    total_count: Optional[int] = Field(None, description="成功删除的报名信息数量")


class GetConfigBody(TypedDict, total=False):
    """获取网络研讨会报名配置的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetConfigResponse(StatusResponse):
    """获取网络研讨会报名配置的返回字段.

    Attributes:
        approve_type: 审批类型：。
        is_collect_question: 是否收集问题：。
        no_registration_needed_for_staff: 本企业成员无需报名：。
        question_list: 报名问题列表，详见Question。
    """

    approve_type: Optional[int] = Field(None, description="审批类型：")
    is_collect_question: Optional[int] = Field(None, description="是否收集问题：")
    no_registration_needed_for_staff: Optional[bool] = Field(
        None, description="本企业成员无需报名："
    )
    question_list: Optional[list[JSONObject]] = Field(
        None, description="报名问题列表，详见Question"
    )


class ImportBody(TypedDict, total=False):
    """导入网络研讨会报名信息的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        enroll_list: 报名成员列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    enroll_list: Required[list[Enrollee]]


class ImportResponse(StatusResponse):
    """导入网络研讨会报名信息的返回字段.

    Attributes:
        total_count: 成功导入的报名信息条数。
        enroll_list: 报名成员列表。
    """

    total_count: Optional[int] = Field(None, description="成功导入的报名信息条数")
    enroll_list: Optional[list[JSONObject]] = Field(None, description="报名成员列表")


class ListBody(TypedDict, total=False):
    """获取网络研讨会报名信息的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会 ID，协议字段 meetingid，必填。
        status: 审批状态筛选字段，默认返回全部。审批状态：0：全部。1：待审批。2：已拒绝。3：已批准。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 分页大小，最大50条。默认值为50。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    status: IntOption[Literal[0, 1, 2, 3]]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=50)]


class ListResponse(StatusResponse):
    """获取网络研讨会报名信息的返回字段.

    Attributes:
        has_more: 是否还有待拉取的成员列表。
        next_cursor: 分页用，下一次拉取列表将该字段填入cursor字段。
        enroll_list: 当前页的报名列表。
    """

    has_more: Optional[bool] = Field(None, description="是否还有待拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    enroll_list: Optional[list[JSONObject]] = Field(
        None, description="当前页的报名列表"
    )


class QueryByTmpOpenIdBody(TypedDict, total=False):
    """获取网络研讨会成员报名 ID的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会ID，协议字段 meetingid，必填。
        sorting_rules: 查询报名 ID 的排序规则。当该账号存在多条报名记录（手机号导入、手动报名等）时，该接口返回的顺序。1：优先查询手机号导入报名，再查询成员手动报名，默认值。2：优先查询成员手动报名，再查手机号导入。
        tmp_open_id_list: 当场会议的成员临时 ID（适用于所有成员）数组，单次最多支持500条，协议字段 tmp_openid_list，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sorting_rules: IntOption[Literal[1, 2]]
    tmp_open_id_list: Required[
        Annotated[list[str], Field(alias="tmp_openid_list", max_length=500)]
    ]


class QueryByTmpOpenIdResponse(StatusResponse):
    """获取网络研讨会成员报名 ID的返回字段.

    Attributes:
        enroll_id_list: 成员报名 ID 数组，仅返回已报名成员的报名 ID，若传入的成员无人报名，则无该字段。
    """

    enroll_id_list: Optional[list[JSONObject]] = Field(
        None,
        description="成员报名 ID 数组，仅返回已报名成员的报名 ID，若传入的成员无人报名，则无该字段",
    )


class SetConfigBody(TypedDict, total=False):
    """修改网络研讨会报名配置的 JSON 业务字段.

    Attributes:
        meeting_id: 网络研讨会 ID，协议字段 meetingid，必填。
        approve_type: 报名审批方式，1 自动审批（默认），2 手动审批。
        is_collect_question: 是否收集问题，1 不收集（默认），2 收集。
        no_registration_needed_for_staff: 传 True 免除本企业成员报名。默认 False，所有成员均须报名。
        question_list: 报名问题列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    approve_type: IntOption[Literal[1, 2]]
    is_collect_question: IntOption[Literal[1, 2]]
    no_registration_needed_for_staff: bool
    question_list: list[RegistrationQuestion]


class SetConfigResponse(StatusResponse):
    """修改网络研讨会报名配置的返回字段.

    Attributes:
        question_count: 报名问题数量，不收集问题时该字段返回0。
    """

    question_count: Optional[int] = Field(
        None, description="报名问题数量，不收集问题时该字段返回0"
    )
