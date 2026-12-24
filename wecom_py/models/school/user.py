"""企业微信 school.user 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, RequestFields, max_utf8_bytes
from ...core.models import StatusResponse as StatusResponse


class Child(RequestFields, total=False):
    """家长关联的学生.

    Attributes:
        student_userid: 必填。学生 UserID。
        relation: 与学生的关系。
    """

    student_userid: Required[str]
    relation: str


class Parent(RequestFields, total=False):
    """批量维护的家长信息.

    Attributes:
        parent_userid: 必填。家长 UserID。
        new_parent_userid: 更新后的家长标识。
        mobile: 家长手机号。
        to_invite: 是否发送邀请。
        children: 关联学生及关系。
    """

    parent_userid: Required[str]
    new_parent_userid: str
    mobile: str
    to_invite: bool
    children: list[Child]


class Student(RequestFields, total=False):
    """批量维护的学生信息.

    Attributes:
        student_userid: 必填。学生 UserID。
        new_student_userid: 更新后的学生标识。
        mobile: 学生手机号。
        to_invite: 是否邀请。
        name: 姓名。
        department: 所在部门标识列表。
    """

    student_userid: Required[str]
    new_student_userid: str
    mobile: str
    to_invite: bool
    name: str
    department: list[int]


class BatchCreateParentBody(TypedDict, total=False):
    """批量创建家长的 JSON 业务字段.

    Attributes:
        parents: 家长列表，每次最多100个，必填。
    """

    parents: Required[list[Parent]]


class BatchCreateParentResponse(StatusResponse):
    """批量创建家长的返回字段.

    Attributes:
        result_list: 失败列表。
    """

    result_list: JSONValue = Field(None, description="失败列表")


class BatchCreateStudentBody(TypedDict, total=False):
    """批量创建学生的 JSON 业务字段.

    Attributes:
        students: 学生列表，每次最多100个学生，必填。
    """

    students: Required[list[Student]]


class BatchCreateStudentResponse(StatusResponse):
    """批量创建学生的返回字段.

    Attributes:
        result_list: 失败的学生列表。
    """

    result_list: JSONValue = Field(None, description="失败的学生列表")


class BatchDeleteParentBody(TypedDict, total=False):
    """批量删除家长的 JSON 业务字段.

    Attributes:
        user_id_list: 家长的userid列表，每次最多100个，协议字段 useridlist，必填。
    """

    user_id_list: Required[
        Annotated[list[str], Field(alias="useridlist", max_length=100)]
    ]


class BatchDeleteParentResponse(StatusResponse):
    """批量删除家长的返回字段.

    Attributes:
        result_list: 批量操作结果。
    """

    result_list: JSONValue = Field(None, description="批量操作结果")


class BatchDeleteStudentBody(TypedDict, total=False):
    """批量删除学生的 JSON 业务字段.

    Attributes:
        user_id_list: 学生的userid列表，每次最多100个，协议字段 useridlist，必填。
    """

    user_id_list: Required[
        Annotated[list[str], Field(alias="useridlist", max_length=100)]
    ]


class BatchDeleteStudentResponse(StatusResponse):
    """批量删除学生的返回字段.

    Attributes:
        result_list: 批量操作结果。
    """

    result_list: JSONValue = Field(None, description="批量操作结果")


class BatchUpdateParentBody(TypedDict, total=False):
    """批量更新家长的 JSON 业务字段.

    Attributes:
        parents: 家长列表，每次最多100个。
    """

    parents: Annotated[list[Parent], Field(max_length=100)]


class BatchUpdateParentResponse(StatusResponse):
    """批量更新家长的返回字段.

    Attributes:
        result_list: 失败的学生列表。
    """

    result_list: JSONValue = Field(None, description="失败的学生列表")


class BatchUpdateStudentBody(TypedDict, total=False):
    """批量更新学生的 JSON 业务字段.

    Attributes:
        students: 学生列表，每次最多100个。
    """

    students: Annotated[list[Student], Field(max_length=100)]


class BatchUpdateStudentResponse(StatusResponse):
    """批量更新学生的返回字段.

    Attributes:
        result_list: 失败的学生列表。
    """

    result_list: JSONValue = Field(None, description="失败的学生列表")


class CreateParentBody(TypedDict, total=False):
    """创建家长的 JSON 业务字段.

    Attributes:
        parent_user_id: 家长UserID。学校内必须唯一，可以与企业通讯录内成员UserID相同。不区分大小写，长度为1~64个字节。只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 parent_userid，必填。
        mobile: 家长手机号，必填。
        to_invite: 是否发起邀请，默认为true，仅验证的学校才能发起邀请。
        children: 家长的孩子列表，最多10，必填。
    """

    parent_user_id: Required[
        Annotated[str, Field(alias="parent_userid"), max_utf8_bytes(64)]
    ]
    mobile: Required[str]
    to_invite: bool
    children: Required[list[Child]]


class CreateStudentBody(TypedDict, total=False):
    """创建学生的 JSON 业务字段.

    Attributes:
        student_user_id: 学生UserID。学校内必须唯一，可以与企业通讯录内成员UserID相同。不区分大小写，长度为1~64个字节。只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 student_userid，必填。
        mobile: 学生手机号。
        to_invite: 是否发起邀请，默认为true，仅验证的学校才能发起邀请。
        name: 学生姓名，长度为1~32个字符，必填。
        department: 学生所在的班级id列表,不超过20个，必填。
    """

    student_user_id: Required[
        Annotated[str, Field(alias="student_userid"), max_utf8_bytes(64)]
    ]
    mobile: str
    to_invite: bool
    name: Required[Annotated[str, Field(max_length=32)]]
    department: Required[Annotated[list[int], Field(max_length=20)]]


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

    result_list: JSONValue = Field(None, description="二维码列表")


class GetResponse(StatusResponse):
    """读取学生或家长的返回字段.

    Attributes:
        user_type: 用户类型:1表示学生，2表示家长。
        student: 学生字段，user_type为1时返回该字段。
        parent: 学生家长，user_type为2时返回该字段。
    """

    user_type: JSONValue = Field(None, description="用户类型:1表示学生，2表示家长")
    student: JSONValue = Field(None, description="学生字段，user_type为1时返回该字段")
    parent: JSONValue = Field(None, description="学生家长，user_type为2时返回该字段")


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

    health_infos: JSONValue = Field(None, description="health_infos")
    question_templates: JSONValue = Field(None, description="question_templates")
    template_id: JSONValue = Field(
        None, description="该问题模版的id，可以通过该id判断问题是否有更新"
    )
    ending: JSONValue = Field(None, description="是否结束")
    next_key: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )


class ListParentResponse(StatusResponse):
    """获取部门家长详情的返回字段.

    Attributes:
        parents: 学生关联的家长信息。
    """

    parents: JSONValue = Field(None, description="parents")


class ListResponse(StatusResponse):
    """获取部门学生详情的返回字段.

    Attributes:
        students: 学生列表。
    """

    students: JSONValue = Field(None, description="学生列表")


class UpdateParentBody(TypedDict, total=False):
    """更新家长的 JSON 业务字段.

    Attributes:
        parent_user_id: 家长UserID。学校内必须唯一。不区分大小写，长度为1~64个字节。只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 parent_userid，必填。
        new_parent_user_id: 更新的家长UserID。不能与已经存在的家长UserID相同。每个家长仅能更新一次，协议字段 new_parent_userid。
        mobile: 家长手机号。
        children: 家长的孩子列表，该字段是全量更新，如果孩子列表为空则忽略该字段，最多10个。
    """

    parent_user_id: Required[
        Annotated[str, Field(alias="parent_userid"), max_utf8_bytes(64)]
    ]
    new_parent_user_id: Annotated[str, Field(alias="new_parent_userid")]
    mobile: str
    children: list[Child]


class UpdateStudentBody(TypedDict, total=False):
    """更新学生的 JSON 业务字段.

    Attributes:
        student_user_id: 学生UserID。学校内必须唯一。不区分大小写，长度为1~64个字节。只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 student_userid，必填。
        mobile: 学生手机号。
        new_student_user_id: 要变更的学生UserID,不能与已存在的UserID相同。每个学生仅能修改一次，协议字段 new_student_userid。
        name: 学生姓名，长度为1~32个字符。
        department: 学生所在的班级id列表,不超过20个。
    """

    student_user_id: Required[
        Annotated[str, Field(alias="student_userid"), max_utf8_bytes(64)]
    ]
    mobile: str
    new_student_user_id: Annotated[str, Field(alias="new_student_userid")]
    name: Annotated[str, Field(max_length=32)]
    department: Annotated[list[int], Field(max_length=20)]
