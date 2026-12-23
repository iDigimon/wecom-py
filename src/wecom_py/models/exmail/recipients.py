"""邮箱与邮件群组使用的地址和组织列表."""

from ...core.models import RequestFields


class AddressList(RequestFields, total=False):
    """邮箱地址、成员或群组的字符串列表.

    Attributes:
        list: 邮箱地址、成员标识或群组地址。
    """

    list: list[str]


class OrganizationList(RequestFields, total=False):
    """邮箱所属组织列表.

    Attributes:
        list: 部门或标签标识。
    """

    list: list[int]
