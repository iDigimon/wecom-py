"""企业微信 menu 数据模型."""

from typing_extensions import Required, TypedDict

from ..core.models import RequestFields
from ..core.models import StatusResponse as StatusResponse


class SubButton(RequestFields, total=False):
    """二级菜单项.

    Attributes:
        name: 必填。按钮名称。
        type: 必填。响应动作类型。
        key: 点击事件使用的标识。
        url: 网页地址。
        appid: 小程序标识。
        pagepath: 小程序页面路径。
    """

    name: Required[str]
    type: Required[str]
    key: str
    url: str
    appid: str
    pagepath: str


class MenuButton(RequestFields, total=False):
    """一级菜单项.

    Attributes:
        name: 必填。菜单名称。
        type: 不含子菜单时填写的响应动作类型。
        key: 点击事件使用的标识。
        url: 网页地址。
        appid: 小程序标识。
        pagepath: 小程序页面路径。
        sub_button: 二级菜单列表。
    """

    name: Required[str]
    type: str
    key: str
    url: str
    appid: str
    pagepath: str
    sub_button: list[SubButton]


class CreateBody(TypedDict, total=False):
    """创建菜单的 JSON 业务字段.

    Attributes:
        button: 一级菜单数组，个数应为1~3个，必填。
    """

    button: Required[list[MenuButton]]
