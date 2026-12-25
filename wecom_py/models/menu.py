"""企业微信应用菜单的创建参数和查询结果."""

from typing import Annotated, Any, Mapping

from pydantic import Field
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
        button: 提供 1 至 3 项一级菜单，每项可含 1 至 5 项二级菜单。点击按钮须有 key，网页按钮须有 url，小程序按钮须有 appid 和 pagepath，必填。
    """

    button: Required[Annotated[list[MenuButton], Field(min_length=1, max_length=3)]]


def _check_action(button: Mapping[str, Any]) -> None:
    """检查创建菜单时叶子按钮的动作参数.

    Args:
        button: 使用协议字段名的一级或二级按钮。

    Raises:
        ValueError: 缺少动作类型或对应的必填参数。
    """
    action = button.get("type", "").strip()
    if not action:
        raise ValueError("Menu actions require a type")
    if action == "view" and not button.get("url", "").strip():
        raise ValueError("A view button requires url")
    if action == "view_miniprogram" and not (
        button.get("appid", "").strip() and button.get("pagepath", "").strip()
    ):
        raise ValueError("A mini program button requires appid and pagepath")
    if (
        action
        in (
            "click",
            "scancode_push",
            "scancode_waitmsg",
            "pic_sysphoto",
            "pic_photo_or_album",
            "pic_weixin",
            "location_select",
        )
        and not button.get("key", "").strip()
    ):
        raise ValueError("An event button requires key")


def _check_menu(body: Mapping[str, Any]) -> None:
    """仅在创建菜单时校验层级和动作，保留查询结果中的扩展字段.

    Args:
        body: 已完成类型校验的创建请求。

    Raises:
        ValueError: 子菜单数量、层级或按钮参数不合规。
    """
    for button in body["button"]:
        if "sub_button" not in button:
            _check_action(button)
            continue
        children = button["sub_button"]
        if not 1 <= len(children) <= 5:
            raise ValueError("Expected 1 to 5 submenu items")
        for child in children:
            # 官方示例在部分二级按钮中保留了空的 sub_button 数组。
            if child.get("sub_button"):
                raise ValueError("Menus support only two levels")
            _check_action(child)


class GetResponse(StatusResponse):
    """当前应用发布的菜单.

    Attributes:
        button: 一级菜单及其子菜单，按钮的扩展字段原样保留。
    """

    button: list[MenuButton]
