"""企业微信 agent 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import AfterValidator, Field
from typing_extensions import Required, TypedDict

from ..core.models import BinaryFlag, JSONObject, JSONValue, RequestFields
from ..core.models import StatusResponse as StatusResponse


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


class MigrateCustomizedAppBody(TypedDict, total=False):
    """将自建应用迁至指定代开发模板时的业务凭据.

    Attributes:
        suite_access_token: 代开发应用模版接口调用凭证，获取方法与第三方应用凭证相同，必填。
    """

    suite_access_token: Required[str]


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


class DeleteBody(TypedDict, total=False):
    """删除应用的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]


class GetAdminListResponse(StatusResponse):
    """获取应用管理员列表的返回字段.

    Attributes:
        admin: 应用的管理员列表（不包括外部管理员）。
    """

    admin: JSONValue = Field(None, description="应用的管理员列表（不包括外部管理员）")


class GetPermissionsResponse(StatusResponse):
    """获取应用权限详情的返回字段.

    Attributes:
        app_permissions: 应用的权限列表，应用权限为字符串类型，应用权限对应的字符串描述参考附录。
        app_permissions_ext: 应用权限的扩展信息，若存在应用权限为二次授权并且有时效时，返回该字段列表。
    """

    app_permissions: JSONValue = Field(
        None,
        description="应用的权限列表，应用权限为字符串类型，应用权限对应的字符串描述参考附录",
    )
    app_permissions_ext: JSONValue = Field(
        None,
        description="应用权限的扩展信息，若存在应用权限为二次授权并且有时效时，返回该字段列表",
    )


class GetResponse(StatusResponse):
    """获取指定的应用详情的返回字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid。
        name: 企业应用名称。
        square_logo_url: 企业应用方形头像。
        description: 企业应用详情。
        allow_user_infos: 企业应用可见范围（人员），其中包括userid，协议字段 allow_userinfos。
        allow_partys: 企业应用可见范围（部门）。
        allow_tags: 企业应用可见范围（标签）。
        close: 企业应用是否被停用。
        redirect_domain: 企业应用可信域名。
        report_location_flag: 企业应用是否打开地理位置上报 0：不上报。
        is_report_enter: 是否上报用户进入应用事件，协议字段 isreportenter。
        home_url: 应用主页url。
        customized_publish_status: 代开发自建应用返回该字段，表示代开发发布状态。
    """

    agent_id: JSONValue = Field(None, alias="agentid", description="企业应用id")
    name: JSONValue = Field(None, description="企业应用名称")
    square_logo_url: JSONValue = Field(None, description="企业应用方形头像")
    description: JSONValue = Field(None, description="企业应用详情")
    allow_user_infos: JSONValue = Field(
        None,
        alias="allow_userinfos",
        description="企业应用可见范围（人员），其中包括userid",
    )
    allow_partys: JSONValue = Field(None, description="企业应用可见范围（部门）")
    allow_tags: JSONValue = Field(None, description="企业应用可见范围（标签）")
    close: JSONValue = Field(None, description="企业应用是否被停用")
    redirect_domain: JSONValue = Field(None, description="企业应用可信域名")
    report_location_flag: JSONValue = Field(
        None, description="企业应用是否打开地理位置上报 0：不上报"
    )
    is_report_enter: JSONValue = Field(
        None, alias="isreportenter", description="是否上报用户进入应用事件"
    )
    home_url: JSONValue = Field(None, description="应用主页url")
    customized_publish_status: JSONValue = Field(
        None, description="代开发自建应用返回该字段，表示代开发发布状态"
    )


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

    type: JSONValue = Field(None, description="type")
    image: JSONValue = Field(None, description="image")
    replace_user_data: JSONValue = Field(None, description="replace_user_data")


class ListGroupResponse(StatusResponse):
    """获取企业应用分组列表的返回字段.

    Attributes:
        group_list: 所有应用分组列表，当grouplist size为0时，删除所有分组，协议字段 grouplist。
    """

    group_list: JSONValue = Field(
        None,
        alias="grouplist",
        description="所有应用分组列表，当grouplist size为0时，删除所有分组",
    )


class ListResponse(StatusResponse):
    """获取access_token对应的应用列表的返回字段.

    Attributes:
        agent_list: 当前凭证可访问的应用列表，协议字段 agentlist。
    """

    agent_list: JSONValue = Field(
        None, alias="agentlist", description="当前凭证可访问的应用列表"
    )


class ReplaceGroupBody(TypedDict, total=False):
    """批量设置分组的 JSON 业务字段.

    Attributes:
        reset: 传 True 恢复默认分组排序，传 False 或省略时须提供 group_list。
        group_list: 完整的应用分组列表。传空列表删除所有分组，协议字段 grouplist。
    """

    reset: bool
    group_list: Annotated[list[JSONObject], Field(alias="grouplist")]


class SetBody(TypedDict, total=False):
    """设置应用的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
        report_location_flag: 0 不上报地理位置，1 在进入会话时上报。
        logo_media_id: 企业应用头像的mediaid，通过接口上传图片获得mediaid，上传后会自动裁剪成方形和圆形两个头像，协议字段 logo_mediaid。
        name: 企业应用名称，长度不超过32个utf8字符。
        description: 企业应用详情，长度为4至120个utf8字符。
        redirect_domain: 企业应用可信域名。注意：域名需通过所有权校验，否则jssdk功能将受限，此时返回。
        is_report_enter: 是否上报用户进入应用事件。0：不接收；1：接收，协议字段 isreportenter。
        home_url: 应用主页url。url必须以http或者https开头（为了提高安全性，建议使用https）。
        group_id: 应用所在分组的标识，协议字段 groupid。
        order: 应用在分组中的排序值。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    report_location_flag: BinaryFlag
    logo_media_id: Annotated[str, Field(alias="logo_mediaid")]
    name: str
    description: str
    redirect_domain: str
    is_report_enter: Annotated[BinaryFlag, Field(alias="isreportenter")]
    home_url: str
    group_id: Annotated[int, Field(alias="groupid")]
    order: int


class SetScopeBody(TypedDict, total=False):
    """设置授权应用可见范围的 JSON 业务字段.

    Attributes:
        agent_id: 企业应用标识，协议字段 agentid，必填。
        allow_user: 应用可见范围（成员）若未填该字段，则清空可见范围中成员列表。
        allow_party: 应用可见范围（部门）若未填该字段，则清空可见范围中部门列表。
        allow_tag: 应用可见范围（标签）若未填该字段，则清空可见范围中标签列表。
    """

    agent_id: Required[Annotated[int, Field(alias="agentid")]]
    allow_user: list[str]
    allow_party: list[int]
    allow_tag: list[int]


class SetScopeResponse(StatusResponse):
    """设置授权应用可见范围的返回字段.

    Attributes:
        invalid_user: 非法成员列表，协议字段 invaliduser。
        invalid_party: 非法部门列表，协议字段 invalidparty。
        invalid_tag: 非法标签列表，协议字段 invalidtag。
    """

    invalid_user: JSONValue = Field(
        None, alias="invaliduser", description="非法成员列表"
    )
    invalid_party: JSONValue = Field(
        None, alias="invalidparty", description="非法部门列表"
    )
    invalid_tag: JSONValue = Field(None, alias="invalidtag", description="非法标签列表")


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
