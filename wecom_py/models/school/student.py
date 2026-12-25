"""学生通讯录的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    JSONObject,
    RequestFields,
    StatusResponse,
    max_utf8_bytes,
)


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

    result_list: Optional[list[JSONObject]] = Field(None, description="失败的学生列表")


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

    result_list: Optional[list[JSONObject]] = Field(None, description="批量操作结果")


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

    result_list: Optional[list[JSONObject]] = Field(None, description="失败的学生列表")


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


class ListResponse(StatusResponse):
    """获取部门学生详情的返回字段.

    Attributes:
        students: 学生列表。
    """

    students: Optional[list[JSONObject]] = Field(None, description="学生列表")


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
