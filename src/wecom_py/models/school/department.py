"""企业微信 school.department 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段.

    Attributes:
        name: 部门名称。长度限制为1~32个字符，字符不能包括-:*?"&lt;&gt;/，*，当设置了入学年份和标准年级时，该参数将被忽略。
        parent_id: 父部门id，32位整型，协议字段 parentid，必填。
        id: 部门id，32位整型，指定时必须大于1。若不填该参数，将自动生成id。
        type: 部门类型，32位整型，1表示班级，2表示年级，3表示学段，4表示校区，必填。
        register_year: 入学年份，32位整型，格式为YYYY，输入范围为1970～2100，仅当部门类型为年级（2）时生效，**如果在创建标准年级时不填此参数，则由系统自动计算出入学年份**。
        standard_grade: 标准年级，32位整型，参数值含义详见，仅当部门类型为年级（2）时生效。
        order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        department_admins: 部门管理员列表。
    """

    name: str
    parent_id: Required[Annotated[int, Field(alias="parentid")]]
    id: int
    type: Required[int]
    register_year: int
    standard_grade: int
    order: int
    department_admins: list[JSONObject]


class CreateResponse(StatusResponse):
    """创建部门的返回字段.

    Attributes:
        id: 创建的部门id。
    """

    id: JSONValue = Field(None, description="创建的部门id")


class ListResponse(StatusResponse):
    """获取部门列表的返回字段.

    Attributes:
        departments: 部门列表数据。
    """

    departments: JSONValue = Field(None, description="部门列表数据")


class UpdateBody(TypedDict, total=False):
    """更新部门的 JSON 业务字段.

    Attributes:
        name: 部门名称，如果部门为标准年级则忽略该字段。长度限制为1~32个字符，字符不能包括-:*?"&lt;&gt;/，*。
        parent_id: 父部门id，32位整型，协议字段 parentid。
        id: 部门id，32位整型，必须大于0，必填。
        register_year: 入学年份，32位整型，格式为YYYY，输入范围为1970～2100，仅当部门类型为年级（2）时生效。
        standard_grade: 标准年级，32位整型，参数值含义详见，仅当部门类型为年级（2）时生效。
        order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        new_id: 修改为新的id。
        department_admins: 部门管理员列表。
    """

    name: str
    parent_id: Annotated[int, Field(alias="parentid")]
    id: Required[int]
    register_year: int
    standard_grade: int
    order: int
    new_id: int
    department_admins: list[JSONObject]
