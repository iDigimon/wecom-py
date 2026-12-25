"""微盘空间、成员与容量的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, StatusResponse, UInt32
from .member import DriveMember


class MngCapacityResponse(StatusResponse):
    """获取盘容量信息的返回字段.

    Attributes:
        total_capacity_for_all: 全员容量总数,单位是B。
        total_capacity_for_vip: 专业容量总数,单位是B。
    """

    total_capacity_for_all: Optional[int] = Field(
        None, description="全员容量总数,单位是B"
    )
    total_capacity_for_vip: Optional[int] = Field(
        None, description="专业容量总数,单位是B"
    )


class MngProInfoResponse(StatusResponse):
    """获取盘专业版信息的返回字段.

    Attributes:
        is_pro: true为专业版，false为不是专业版。
        total_vip_acct_num: 总的vip账号数量。
        use_vip_acct_num: 已使用的vip账号数量。
        pro_expire_time: 专业版到期时间，时间戳，精确到秒。
    """

    is_pro: Optional[bool] = Field(None, description="true为专业版，false为不是专业版")
    total_vip_acct_num: Optional[int] = Field(None, description="总的vip账号数量")
    use_vip_acct_num: Optional[int] = Field(None, description="已使用的vip账号数量")
    pro_expire_time: Optional[int] = Field(
        None, description="专业版到期时间，时间戳，精确到秒"
    )


class NewSpaceInfoBody(TypedDict, total=False):
    """获取空间信息的 JSON 业务字段.

    Attributes:
        space_id: 空间spaceid，协议字段 spaceid，必填。
    """

    space_id: Required[Annotated[str, Field(alias="spaceid")]]


class NewSpaceInfoResponse(StatusResponse):
    """获取空间信息的返回字段.

    Attributes:
        space_info: 空间信息。
    """

    space_info: Optional[JSONObject] = Field(None, description="空间信息")


class SpaceAclAddBody(TypedDict, total=False):
    """添加成员/部门的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
        auth_info: 被添加的空间成员信息，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    auth_info: Required[list[DriveMember]]


class SpaceAclDelBody(TypedDict, total=False):
    """移除成员/部门的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
        auth_info: 被移除的空间成员信息，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    auth_info: Required[list[DriveMember]]


class SpaceCreateBody(TypedDict, total=False):
    """新建空间的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_name: 空间标题，必填。
        auth_info: 空间其他成员信息。
        space_sub_type: 微盘空间的子类型。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_name: Required[str]
    auth_info: list[DriveMember]
    space_sub_type: UInt32


class SpaceCreateResponse(StatusResponse):
    """新建空间的返回字段.

    Attributes:
        space_id: 空间id，协议字段 spaceid。
    """

    space_id: Optional[str] = Field(None, alias="spaceid", description="空间id")


class SpaceDismissBody(TypedDict, total=False):
    """解散空间的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]


class SpaceInfoBody(TypedDict, total=False):
    """获取空间信息的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]


class SpaceInfoResponse(StatusResponse):
    """获取空间信息的返回字段.

    Attributes:
        space_info: 微盘空间详情。
    """

    space_info: Optional[JSONObject] = Field(None, description="space_info")


class SpaceRenameBody(TypedDict, total=False):
    """重命名空间的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
        space_name: 重命名后的空间名，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    space_name: Required[str]


class SpaceSettingBody(TypedDict, total=False):
    """修改微盘空间权限的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
        enable_watermark: 是否启用水印。仅专业版企业可设置，省略则保持原设置。
        add_member_only_admin: 是否仅允许管理员增减空间成员和修改文件分享设置，省略则保持原设置。
        enable_share_url: 是否启用成员邀请链接，省略则保持原设置。
        share_url_no_approve: 是否允许通过链接免审批加入空间，省略则保持原设置。
        share_url_no_approve_default_auth: 邀请链接默认权限。1 仅下载，2 可编辑，4 仅预览，5 可上传下载，200 自定义权限。省略则保持原权限。
        ban_share_external: 是否禁止分享到企业外部。
        default_file_scope: 空间中文件的默认访问范围。
        enable_confidential_mode: 是否开启保密模式。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    enable_watermark: bool
    add_member_only_admin: bool
    enable_share_url: bool
    share_url_no_approve: bool
    share_url_no_approve_default_auth: IntOption[Literal[1, 2, 4, 5, 200]]
    ban_share_external: bool
    default_file_scope: UInt32
    enable_confidential_mode: bool


class SpaceShareBody(TypedDict, total=False):
    """获取邀请链接的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]


class SpaceShareResponse(StatusResponse):
    """获取邀请链接的返回字段.

    Attributes:
        space_share_url: 邀请链接。
    """

    space_share_url: Optional[str] = Field(None, description="邀请链接")
