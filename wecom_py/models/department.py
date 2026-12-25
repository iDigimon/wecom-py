"""企业微信 department 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import TypedDict

from ..core.models import JSONObject
from ..core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建部门的 JSON 业务字段.

    Attributes:
        name_en: 英文名称。同一个层级的部门名称不能重复。需要在管理后台开启多语言支持才能生效。长度限制为1~64个字符，字符不能包括:*?"<>｜。
        order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        id: 部门id，32位整型，指定时必须大于1。若不填该参数，将自动生成id。
    """

    name_en: Annotated[Optional[str], Field(max_length=64)]
    order: Optional[int]
    id: Optional[int]


class CreateResponse(StatusResponse):
    """创建部门的返回字段.

    Attributes:
        id: 创建的部门id。
    """

    id: Optional[StrictInt] = Field(None, description="创建的部门id")


class GetResponse(StatusResponse):
    """获取单个部门详情的返回字段.

    Attributes:
        department: 部门详情。
    """

    department: Optional[JSONObject] = Field(None, description="部门详情")


class ListResponse(StatusResponse):
    """获取部门列表的返回字段.

    Attributes:
        department: 部门列表数据。
    """

    department: Optional[list[JSONObject]] = Field(None, description="部门列表数据")


class SimpleListResponse(StatusResponse):
    """获取子部门ID列表的返回字段.

    Attributes:
        department_id: 部门列表数据。
    """

    department_id: Optional[list[JSONObject]] = Field(None, description="部门列表数据")


class UpdateBody(TypedDict, total=False):
    """更新部门的 JSON 业务字段.

    Attributes:
        name: 部门名称。长度限制为1~64个UTF-8字符，字符不能包括:*?"<>｜。
        name_en: 英文名称，需要在管理后台开启多语言支持才能生效。长度限制为1~64个字符，字符不能包括:*?"<>｜。
        parent_id: 父部门id，协议字段 parentid。
        order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
    """

    name: Optional[str]
    name_en: Annotated[Optional[str], Field(max_length=64)]
    parent_id: Annotated[Optional[int], Field(alias="parentid")]
    order: Optional[int]


class CreateRequestBody(CreateBody):
    """Create Request Body 字段.

    Attributes:
        name: 部门名称。同一个层级的部门名称不能重复。长度限制为1~64个UTF-8字符，字符不能包括:*?"&lt;&gt;｜，最短长度 1。
        parent_id: 父部门id，32位整型，协议字段 parentid。
    """

    name: Annotated[str, Field(min_length=1)]
    parent_id: Annotated[int, Field(alias="parentid")]


class UpdateRequestBody(UpdateBody):
    """Update Request Body 字段.

    Attributes:
        department_id: 部门id，协议字段 id。
    """

    department_id: Annotated[int, Field(alias="id")]
