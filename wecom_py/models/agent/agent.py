"""企业应用的配置、授权与迁移的数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONObject, StatusResponse


class MigrateCustomizedAppBody(TypedDict, total=False):
    """将自建应用迁至指定代开发模板时的业务凭据.

    Attributes:
        suite_access_token: 代开发应用模版接口调用凭证，获取方法与第三方应用凭证相同，必填。
    """

    suite_access_token: Required[str]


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

    admin: Optional[list[JSONObject]] = Field(
        None, description="应用的管理员列表（不包括外部管理员）"
    )


class GetPermissionsResponse(StatusResponse):
    """获取应用权限详情的返回字段.

    Attributes:
        app_permissions: 应用的权限列表，应用权限为字符串类型，应用权限对应的字符串描述参考附录。
        app_permissions_ext: 应用权限的扩展信息，若存在应用权限为二次授权并且有时效时，返回该字段列表。
    """

    app_permissions: Optional[list[str]] = Field(
        None,
        description="应用的权限列表，应用权限为字符串类型，应用权限对应的字符串描述参考附录",
    )
    app_permissions_ext: Optional[list[JSONObject]] = Field(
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

    agent_id: Optional[Union[StrictInt, str]] = Field(
        None, alias="agentid", description="企业应用id"
    )
    name: Optional[str] = Field(None, description="企业应用名称")
    square_logo_url: Optional[str] = Field(None, description="企业应用方形头像")
    description: Optional[str] = Field(None, description="企业应用详情")
    allow_user_infos: Optional[JSONObject] = Field(
        None,
        alias="allow_userinfos",
        description="企业应用可见范围（人员），其中包括userid",
    )
    allow_partys: Optional[JSONObject] = Field(
        None, description="企业应用可见范围（部门）"
    )
    allow_tags: Optional[JSONObject] = Field(
        None, description="企业应用可见范围（标签）"
    )
    close: Optional[StrictInt] = Field(None, description="企业应用是否被停用")
    redirect_domain: Optional[str] = Field(None, description="企业应用可信域名")
    report_location_flag: Optional[StrictInt] = Field(
        None, description="企业应用是否打开地理位置上报 0：不上报"
    )
    is_report_enter: Optional[StrictInt] = Field(
        None, alias="isreportenter", description="是否上报用户进入应用事件"
    )
    home_url: Optional[str] = Field(None, description="应用主页url")
    customized_publish_status: Optional[StrictInt] = Field(
        None, description="代开发自建应用返回该字段，表示代开发发布状态"
    )


class ListResponse(StatusResponse):
    """获取access_token对应的应用列表的返回字段.

    Attributes:
        agent_list: 当前凭证可访问的应用列表，协议字段 agentlist。
    """

    agent_list: Optional[list[JSONObject]] = Field(
        None, alias="agentlist", description="当前凭证可访问的应用列表"
    )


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

    invalid_user: Optional[list[str]] = Field(
        None, alias="invaliduser", description="非法成员列表"
    )
    invalid_party: Optional[list[StrictInt]] = Field(
        None, alias="invalidparty", description="非法部门列表"
    )
    invalid_tag: Optional[list[StrictInt]] = Field(
        None, alias="invalidtag", description="非法标签列表"
    )
