"""企业微信 report.grid 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject
from ...core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加网格的 JSON 业务字段.

    Attributes:
        grid_name: 网格名称，不能超过30个字，同一个目标网格下，不能存在同名的同级子网格，必填。
        grid_parent_id: 父节点的id，网格结构层级最多支持10层，必填。
        grid_admin: 网格「负责人」userid列表，每个网格至少1个，最多20个负责人，必填。
        grid_member: 该节点的成员userid列表，不能超过100个，同一个成员最多能成功10个网格的管理员。
    """

    grid_name: Required[str]
    grid_parent_id: Required[str]
    grid_admin: Required[Annotated[list[str], Field(max_length=20)]]
    grid_member: Annotated[list[str], Field(max_length=100)]


class AddCataBody(TypedDict, total=False):
    """添加事件类别的 JSON 业务字段.

    Attributes:
        category_name: 分类名称，不能超过30个字,同一一级分类下的二级分类名字不能一样，必填。
        level: 分类层级，这里只能传1或者2，必填。
        parent_category_id: 所属的一级分类的id，level为2的话必传。
    """

    category_name: Required[str]
    level: Required[int]
    parent_category_id: str


class AddCataResponse(StatusResponse):
    """添加事件类别的返回字段.

    Attributes:
        category_id: 分类id。
    """

    category_id: Optional[str] = Field(None, description="分类id")


class AddResponse(StatusResponse):
    """添加网格的返回字段.

    Attributes:
        grid_id: 网格id。
        invalid_user_ids: 不合法的userid，协议字段 invalid_userids。
    """

    grid_id: Optional[str] = Field(None, description="网格id")
    invalid_user_ids: Optional[list[str]] = Field(
        None, alias="invalid_userids", description="不合法的userid"
    )


class DeleteBody(TypedDict, total=False):
    """删除网格的 JSON 业务字段.

    Attributes:
        grid_id: 网格id，根节点可以填空，必填。
    """

    grid_id: Required[str]


class DeleteCataBody(TypedDict, total=False):
    """删除事件类别的 JSON 业务字段.

    Attributes:
        category_id: 分类id，必填。
    """

    category_id: Required[str]


class GetUserGridInfoBody(TypedDict, total=False):
    """获取用户负责及参与的网格列表的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetUserGridInfoResponse(StatusResponse):
    """获取用户负责及参与的网格列表的返回字段.

    Attributes:
        manage_grids: 作为管理员管理的网格信息。
        joined_grids: 作为成员参与的grid信息。
    """

    manage_grids: Optional[list[JSONObject]] = Field(
        None, description="作为管理员管理的网格信息"
    )
    joined_grids: Optional[list[JSONObject]] = Field(
        None, description="作为成员参与的grid信息"
    )


class ListBody(TypedDict, total=False):
    """获取网格列表的 JSON 业务字段.

    Attributes:
        grid_id: 网格id，不填则表示拉取根节点及其儿子节点。
    """

    grid_id: str


class ListCataResponse(StatusResponse):
    """获取事件类别列表的返回字段.

    Attributes:
        category_list: 上报分类列表。
        cata_list: 网格分类列表。
    """

    category_list: Optional[list[JSONObject]] = Field(None, description="category_list")
    cata_list: Optional[list[JSONObject]] = Field(None, description="网格分类列表")


class ListResponse(StatusResponse):
    """获取网格列表的返回字段.

    Attributes:
        grid_list: 业务网格列表。
    """

    grid_list: Optional[list[JSONObject]] = Field(None, description="grid_list")


class UpdateBody(TypedDict, total=False):
    """编辑网格的 JSON 业务字段.

    Attributes:
        grid_id: 网格id，必填。
        grid_name: 网格名称，不能超过30个字，同一个目标网格下，不能存在同名的同级子网格，必填。
        grid_parent_id: 父节点的id，网格结构层级最多支持10层，必填。
        grid_admin: 网格「负责人」userid列表，每个网格至少1个，最多20个负责人，必填。
        grid_member: 该节点的成员userid列表，不能超过100个，同一个成员最多能成功10个网格的管理员 ，为空则表示清空所有的成员。
    """

    grid_id: Required[str]
    grid_name: Required[str]
    grid_parent_id: Required[str]
    grid_admin: Required[Annotated[list[str], Field(max_length=20)]]
    grid_member: Annotated[list[str], Field(max_length=100)]


class UpdateCataBody(TypedDict, total=False):
    """修改事件类别的 JSON 业务字段.

    Attributes:
        category_id: 分类id，必填。
        category_name: 分类名称，不能超过30个字,同一一级分类下的二级分类名字不能一样，必填。
        level: 分类层级，这里只能传1或者2，必填。
        parent_category_id: 所属的一级分类的id，level为2的话必传。
    """

    category_id: Required[str]
    category_name: Required[str]
    level: Required[int]
    parent_category_id: str


class UpdateResponse(StatusResponse):
    """编辑网格的返回字段.

    Attributes:
        invalid_user_ids: 不合法的userid，协议字段 invalid_userids。
    """

    invalid_user_ids: Optional[list[str]] = Field(
        None, alias="invalid_userids", description="不合法的userid"
    )
