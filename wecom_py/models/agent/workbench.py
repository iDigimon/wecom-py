"""应用工作台模板与展示数据的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import AfterValidator, Field, StrictBool
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, StatusResponse


class WorkbenchLink(RequestFields, total=False):
    """工作台内容的跳转目标.

    Attributes:
        jump_url: 应用主页为网页时使用的跳转地址。
        pagepath: 应用主页为小程序时使用的页面路径。
    """

    jump_url: str
    pagepath: str


class WorkbenchItem(WorkbenchLink, total=False):
    """工作台关键数据项.

    Attributes:
        key: 展示名称，最多 64 个字符。
        data: 必填。展示值，最多 64 个字符。
    """

    key: str
    data: Required[str]


class WorkbenchData(RequestFields, total=False):
    """关键数据型工作台内容.

    Attributes:
        items: 必填。最多展示四项关键数据。
    """

    items: Required[list[WorkbenchItem]]


class WorkbenchImage(WorkbenchLink, total=False):
    """图片型工作台内容.

    Attributes:
        url: 必填。图片地址。
    """

    url: Required[str]


class WorkbenchRow(WorkbenchLink, total=False):
    """工作台列表中的一行.

    Attributes:
        title: 必填。列表文字，最多 128 字节。
    """

    title: Required[str]


class WorkbenchList(RequestFields, total=False):
    """列表型工作台内容.

    Attributes:
        items: 必填。最多展示三行。
    """

    items: Required[list[WorkbenchRow]]


class WorkbenchWebView(WorkbenchLink, total=False):
    """网页型工作台内容.

    Attributes:
        url: 必填。要展示的网页地址。
        enable_webview_click: 允许点击页面内的链接，开启后忽略 jump_url。
    """

    url: Required[str]
    enable_webview_click: bool


class Workbench(RequestFields, total=False):
    """工作台展示数据，按 type 提供同名内容对象.

    Attributes:
        type: 必填。指定工作台的展示类型。
        keydata: 关键数据模板内容。
        image: 图片模板内容。
        list: 列表模板内容。
        webview: 网页模板内容。
    """

    type: Required[Literal["keydata", "image", "list", "webview"]]
    keydata: WorkbenchData
    image: WorkbenchImage
    list: WorkbenchList
    webview: WorkbenchWebView


def _check_workbench(data: Workbench) -> Workbench:
    """核对批量设置工作台时的模板与内容.

    Args:
        data: 单个模板及其展示数据。

    Returns:
        可用于批量设置的原始数据。

    Raises:
        ValueError: 缺少与展示类型对应的内容。
    """
    if data["type"] not in data:
        raise ValueError("Provide the workbench content selected by type")
    return data


class BatchSetWorkbenchDataBody(TypedDict, total=False):
    """批量设置应用在用户工作台展示的数据的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
        user_id_list: 需要设置的用户userid列表，最多1000个，协议字段 userid_list，必填。
        data: 工作台数据。须设置 type 和对应的同名内容对象，必填。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    user_id_list: Required[
        Annotated[list[str], Field(alias="userid_list", max_length=1000)]
    ]
    data: Required[Annotated[Workbench, AfterValidator(_check_workbench)]]


class GetWorkbenchDataBody(TypedDict, total=False):
    """获取应用在用户工作台展示的数据的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
        user_id: 成员标识，协议字段 useridt，必填。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    user_id: Required[Annotated[str, Field(alias="useridt")]]


class GetWorkbenchTemplateBody(TypedDict, total=False):
    """获取应用在工作台展示的模版的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]


class GetWorkbenchTemplateResponse(StatusResponse):
    """获取应用在工作台展示的模版的返回字段.

    Attributes:
        type: 目前支持 "keydata"、 "image"、 "list" 、"webview"。
        image: 若type指定为 "image"，且需要设置企业级别默认数据，则需要设置图片型模版数据,数据结构参考“图片型”。
        replace_user_data: 是否覆盖用户工作台的数据。设置为true的时候，会覆盖企业所有用户当前设置的数据。若设置为false,则不会覆盖用户当前设置的所有数据。默认为false。
    """

    type: Optional[str] = Field(None, description="type")
    image: Optional[JSONObject] = Field(None, description="image")
    replace_user_data: Optional[StrictBool] = Field(
        None, description="replace_user_data"
    )


class SetWorkbenchDataBody(TypedDict, total=False):
    """设置应用在用户工作台展示的数据的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
        user_id: 成员标识，协议字段 userid，必填。
        type: 目前支持 "keydata"、 "image"、 "list" 、"webview"，必填。
        key_data: type 为 "keydata" 时必填，协议字段 keydata。
        image: type 为 "image" 时必填。展示图片及跳转目标。
        list: type 为 "list" 时必填。展示列表及各行的跳转目标。
        webview: type 为 "webview" 时必填。展示网页及点击行为。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    type: Required[Literal["keydata", "image", "list", "webview"]]
    key_data: Annotated[WorkbenchData, Field(alias="keydata")]
    image: WorkbenchImage
    list: WorkbenchList
    webview: WorkbenchWebView


class SetWorkbenchTemplateBody(TypedDict, total=False):
    """设置应用在工作台展示的模版的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
        type: 模板类型。传 "normal" 恢复普通展示模式，必填。
        key_data: type 为 "keydata" 时的默认关键数据，协议字段 keydata。
        image: type 为 "image" 时的默认图片和跳转链接。
        list: type 为 "list" 时的默认展示列表。
        webview: type 为 "webview" 时的默认展示网页。
        replace_user_data: 传 True 覆盖所有成员的工作台数据，默认 False。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    type: Required[Literal["keydata", "image", "list", "webview", "normal"]]
    key_data: Annotated[WorkbenchData, Field(alias="keydata")]
    image: WorkbenchImage
    list: WorkbenchList
    webview: WorkbenchWebView
    replace_user_data: bool


class GetWorkbenchDataResponse(StatusResponse):
    """成员工作台展示的数据.

    Attributes:
        data: 成员工作台展示的数据。
    """

    data: Optional[JSONObject] = Field(None, description="成员工作台展示的数据")
