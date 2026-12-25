"""企业微信 school.department 数据模型."""

from typing import Annotated, Literal, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class SchoolAdministrator(RequestFields, total=False):
    """学校部门管理员.

    Attributes:
        op: 更新管理员时的操作。
        userid: 管理员 UserID。
        type: 校区负责人、年级负责人、班主任、任课老师或学段负责人。
        subject: 任教科目。
    """

    op: int
    userid: str
    type: IntOption[Literal[1, 2, 3, 4, 5]]
    subject: str


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段.

    Attributes:
        name: 部门名称。长度限制为1~32个字符，字符不能包括-:*?"<>/，*，当设置了入学年份和标准年级时，该参数将被忽略。
        parent_id: 父部门id，32位整型，协议字段 parentid，必填。
        id: 部门id，32位整型，指定时必须大于1。若不填该参数，将自动生成id。
        type: 部门类型，32位整型，1表示班级，2表示年级，3表示学段，4表示校区，必填。
        register_year: 入学年份，32位整型，格式为YYYY，输入范围为1970～2100，仅当部门类型为年级（2）时生效，如果在创建标准年级时不填此参数，则由系统自动计算出入学年份。
        standard_grade: 标准年级，32位整型，仅当部门类型为年级（2）时生效。
        order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        department_admins: 部门管理员列表。
    """

    name: Annotated[str, Field(max_length=32)]
    parent_id: Required[Annotated[int, Field(alias="parentid")]]
    id: int
    type: Required[IntOption[Literal[1, 2, 3, 4]]]
    register_year: int
    standard_grade: int
    order: int
    department_admins: list[SchoolAdministrator]


class CreateResponse(StatusResponse):
    """创建部门的返回字段.

    Attributes:
        id: 创建的部门id。
    """

    id: Optional[Union[StrictInt, str]] = Field(None, description="创建的部门id")


class ListResponse(StatusResponse):
    """获取部门列表的返回字段.

    Attributes:
        departments: 部门列表数据。
    """

    departments: Optional[list[JSONObject]] = Field(None, description="部门列表数据")


class UpdateBody(TypedDict, total=False):
    """更新部门的 JSON 业务字段.

    Attributes:
        name: 部门名称，如果部门为标准年级则忽略该字段。长度限制为1~32个字符，字符不能包括-:*?"<>/，*。
        parent_id: 父部门id，32位整型，协议字段 parentid。
        id: 部门id，32位整型，必须大于0，必填。
        register_year: 入学年份，32位整型，格式为YYYY，输入范围为1970～2100，仅当部门类型为年级（2）时生效。
        standard_grade: 标准年级，32位整型，仅当部门类型为年级（2）时生效。
        order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        new_id: 修改为新的id。
        department_admins: 部门管理员列表。
    """

    name: Annotated[str, Field(max_length=32)]
    parent_id: Annotated[int, Field(alias="parentid")]
    id: Required[int]
    register_year: int
    standard_grade: int
    order: int
    new_id: int
    department_admins: list[SchoolAdministrator]
