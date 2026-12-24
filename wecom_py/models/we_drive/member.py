"""微盘空间和文件共用的授权对象."""

from typing import Literal

from ...core.models import IntOption, RequestFields


class DriveMember(RequestFields, total=False):
    """微盘空间或文件的授权对象.

    Attributes:
        type: 1 个人，2 部门。
        userid: 个人授权的成员 UserID。
        departmentid: 部门授权的部门标识。
        auth: 授予的权限级别。
    """

    type: IntOption[Literal[1, 2]]
    userid: str
    departmentid: int
    auth: int
