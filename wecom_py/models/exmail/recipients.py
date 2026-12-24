"""邮箱与邮件群组使用的地址和组织列表."""

from typing import Any, Mapping, Union

from typing_extensions import Required

from ...core.models import RequestFields, UInt32


class AddressList(RequestFields, total=False):
    """邮箱地址、成员或群组的字符串列表.

    Attributes:
        list: 邮箱地址、成员标识或群组地址。
    """

    list: Required[list[str]]


class OrganizationList(RequestFields, total=False):
    """邮箱所属组织列表.

    Attributes:
        list: 部门或标签标识。
    """

    list: Required[list[UInt32]]


Addresses = Union[str, list[str], AddressList]
Organizations = Union[UInt32, list[UInt32], OrganizationList]


def has_recipients(body: Mapping[str, Any], keys: tuple[str, ...]) -> bool:
    """检查指定的地址或组织字段是否包含非空成员.

    Args:
        body: 完成类型检查的请求协议字段。
        keys: 需要检查的成员字段。

    Returns:
        任一字段提供成员时为真，兼容列表包装对象。
    """
    for key in keys:
        value = body.get(key)
        if isinstance(value, dict):
            value = value.get("list")
        if value not in (None, "", []):
            return True
    return False
