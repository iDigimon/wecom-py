"""企业微信 exmail.group 数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, max_utf8_bytes
from ...core.models import StatusResponse as StatusResponse
from .recipients import Addresses, Organizations, has_recipients


class CreateBody(TypedDict, total=False):
    """创建邮件群组的 JSON 业务字段.

    Attributes:
        group_id: 邮件群组ID，邮箱格式，协议字段 groupid，必填。
        group_name: 邮件群组名称，不能与其他群组重名，长度限定200字节，协议字段 groupname，必填。
        email_list: 邮件组包含的邮箱地址。
        tag_list: 邮件群组包含的标签 ID。
        department_list: 邮件群组包含的部门 ID。
        group_list: 群组内包含的群组邮箱。
        allow_type: 群组使用权限，0 企业成员，1 任何人，2 组内成员，3 自定义成员。
        allow_email_list: 允许使用群组群发的成员邮箱地址，读取成员的字段，协议字段 allow_emaillist。
        allow_department_list: 允许使用群组群发的部门ID，协议字段 allow_departmentlist。
        allow_tag_list: 允许使用群组群发的标签ID，协议字段 allow_taglist。
    """

    group_id: Required[Annotated[str, Field(alias="groupid")]]
    group_name: Required[Annotated[str, Field(alias="groupname"), max_utf8_bytes(200)]]
    email_list: Addresses
    tag_list: Organizations
    department_list: Organizations
    group_list: Addresses
    allow_type: IntOption[Literal[0, 1, 2, 3]]
    allow_email_list: Annotated[Addresses, Field(alias="allow_emaillist")]
    allow_department_list: Annotated[Organizations, Field(alias="allow_departmentlist")]
    allow_tag_list: Annotated[Organizations, Field(alias="allow_taglist")]


class DeleteBody(TypedDict, total=False):
    """删除邮件群组的 JSON 业务字段.

    Attributes:
        group_id: 邮件群组ID，邮箱格式，协议字段 groupid，必填。
    """

    group_id: Required[Annotated[str, Field(alias="groupid")]]


class GetResponse(StatusResponse):
    """获取邮件群组详情的返回字段.

    Attributes:
        group_id: 邮件群组ID，邮箱格式，协议字段 groupid。
        group_name: 邮件群组名称，协议字段 groupname。
        email_list: 群组内成员邮箱地址。
        tag_list: 群组内包含的标签ID。
        department_list: 群组内包含的部门ID。
        group_list: 群组内包含的群组邮箱ID。
        allow_type: 群组使用权限。
        allow_email_list: 允许使用群组群发的成员邮箱地址，协议字段 allow_emaillist。
        allow_department_list: 允许使用群组群发的部门ID，协议字段 allow_departmentlist。
        allow_tag_list: 允许使用群组群发的标签ID，协议字段 allow_taglist。
    """

    group_id: Optional[str] = Field(
        None, alias="groupid", description="邮件群组ID，邮箱格式"
    )
    group_name: Optional[str] = Field(
        None, alias="groupname", description="邮件群组名称"
    )
    email_list: Optional[JSONObject] = Field(None, description="群组内成员邮箱地址")
    tag_list: Optional[JSONObject] = Field(None, description="群组内包含的标签ID")
    department_list: Optional[JSONObject] = Field(
        None, description="群组内包含的部门ID"
    )
    group_list: Optional[JSONObject] = Field(None, description="群组内包含的群组邮箱ID")
    allow_type: Optional[int] = Field(None, description="群组使用权限")
    allow_email_list: Optional[JSONObject] = Field(
        None, alias="allow_emaillist", description="允许使用群组群发的成员邮箱地址"
    )
    allow_department_list: Optional[JSONObject] = Field(
        None, alias="allow_departmentlist", description="允许使用群组群发的部门ID"
    )
    allow_tag_list: Optional[JSONObject] = Field(
        None, alias="allow_taglist", description="允许使用群组群发的标签ID"
    )


class SearchResponse(StatusResponse):
    """模糊搜索邮件群组的返回字段.

    Attributes:
        count: 返回条数。
        groups: 搜索匹配的邮件组。
    """

    count: Optional[Union[StrictInt, str]] = Field(None, description="返回条数")
    groups: Optional[list[JSONObject]] = Field(None, description="groups")


class UpdateBody(TypedDict, total=False):
    """更新邮件群组的 JSON 业务字段.

    Attributes:
        group_id: 邮件群组ID，邮箱格式，协议字段 groupid，必填。
        group_name: 邮件群组名称，不能与其他群组重名，长度限定200字节，协议字段 groupname。
        email_list: 群组内成员邮箱地址，读取成员的字段，不传则不变，传空则清空。成员由email_list，group_list，department_list，tag_list共同组成，不允许全部清空。
        tag_list: 群组内包含的，不传则不变，传空为清空。
        department_list: 群组内包含的，不传则不变，传空为清空。
        group_list: 群组内包含的群组邮箱ID，不传则不变，传空为清空。
        allow_type: 群组使用权限，0 企业成员，1 任何人，2 组内成员，3 自定义成员。
        allow_email_list: 允许使用群组群发的成员邮箱地址，不传则不变，传空为清空，协议字段 allow_emaillist。
        allow_department_list: 允许使用群组群发的部门ID，不传则不变，传空为清空，协议字段 allow_departmentlist。
        allow_tag_list: 允许使用群组群发的标签ID，不传则不变，传空为清空，协议字段 allow_taglist。
    """

    group_id: Required[Annotated[str, Field(alias="groupid")]]
    group_name: Annotated[str, Field(alias="groupname"), max_utf8_bytes(200)]
    email_list: Addresses
    tag_list: Organizations
    department_list: Organizations
    group_list: Addresses
    allow_type: IntOption[Literal[0, 1, 2, 3]]
    allow_email_list: Annotated[Addresses, Field(alias="allow_emaillist")]
    allow_department_list: Annotated[Organizations, Field(alias="allow_departmentlist")]
    allow_tag_list: Annotated[Organizations, Field(alias="allow_taglist")]


def _check_create(body: Mapping[str, Any]) -> None:
    """检查初始成员范围和自定义发信权限.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    members = ("email_list", "group_list", "department_list", "tag_list")
    if not has_recipients(body, members):
        raise ValueError("At least one recipient is required")
    _check_permission(body)


def _check_update(body: Mapping[str, Any]) -> None:
    """防止同时清空全部成员范围和自定义发信权限.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    members = ("email_list", "group_list", "department_list", "tag_list")
    if all(key in body for key in members) and not has_recipients(body, members):
        raise ValueError("At least one recipient is required")
    _check_permission(body)


def _check_permission(body: Mapping[str, Any]) -> None:
    """校验邮件群组自定义使用权限的适用范围.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 权限类型与自定义范围不匹配。
    """
    keys = ("allow_emaillist", "allow_departmentlist", "allow_taglist")
    if body.get("allow_type") == 3 and not has_recipients(body, keys):
        raise ValueError("Custom permissions require a recipient list")
    if body.get("allow_type") in (0, 1, 2) and any(key in body for key in keys):
        raise ValueError("Recipient permissions require allow_type 3")
