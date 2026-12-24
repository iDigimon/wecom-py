"""企业微信 we_drive.we_drive 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    JSONValue,
    RequestFields,
    UInt32,
    UInt64,
)
from ...core.models import StatusResponse as StatusResponse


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


class DriveWatermark(RequestFields, total=False):
    """微盘水印选项.

    Attributes:
        margin_type: 间距类型。
        show_visitor_name: 是否显示访问者名称。
        show_text: 是否显示水印文字。
        text: 自定义文字。
    """

    margin_type: int
    show_visitor_name: bool
    show_text: bool
    text: str


class FileAclAddBody(TypedDict, total=False):
    """新增指定人的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        file_id: 微盘文件 ID，协议字段 fileid，必填。
        auth_info: 添加成员的信息，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]
    auth_info: Required[list[DriveMember]]


class FileAclDelBody(TypedDict, total=False):
    """删除指定人的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        file_id: 微盘文件 ID，协议字段 fileid，必填。
        auth_info: 被移除的成员信息，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]
    auth_info: Required[list[DriveMember]]


class FileCreateBody(TypedDict, total=False):
    """新建文件/微文档的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
        father_id: 父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid，必填。
        file_type: 文件类型, 1:文件夹 3:微文档(文档) 4:微文档(表格)，必填。
        file_name: 文件名字，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    father_id: Required[Annotated[str, Field(alias="fatherid")]]
    file_type: Required[IntOption[Literal[1, 3, 4]]]
    file_name: Required[str]


class FileCreateResponse(StatusResponse):
    """新建文件/微文档的返回字段.

    Attributes:
        file_id: 新建文件的fileid，协议字段 fileid。
        url: 微文档的访问链接，仅在新建微文档时返回。
    """

    file_id: Optional[str] = Field(None, alias="fileid", description="新建文件的fileid")
    url: Optional[str] = Field(
        None, description="微文档的访问链接，仅在新建微文档时返回"
    )


class FileDeleteBody(TypedDict, total=False):
    """删除文件的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        file_id: 微盘文件 ID，协议字段 fileid，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[list[str], Field(alias="fileid")]]


class FileDownloadBody(TypedDict, total=False):
    """下载文件的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        file_id: 待下载的普通文件 ID，不支持文件夹。和 selected_ticket 至少提供一项，协议字段 fileid。
        selected_ticket: 客户端选择文件时返回的临时票据，和 file_id 至少提供一项。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Annotated[str, Field(alias="fileid")]
    selected_ticket: str


class FileDownloadResponse(StatusResponse):
    """下载文件的返回字段.

    Attributes:
        download_url: 下载请求url (有效期2个小时)。
        cookie_name: 下载请求带cookie的key。
        cookie_value: 下载请求带cookie的value。
    """

    download_url: JSONValue = Field(None, description="下载请求url (有效期2个小时)")
    cookie_name: JSONValue = Field(None, description="下载请求带cookie的key")
    cookie_value: JSONValue = Field(None, description="下载请求带cookie的value")


class FileInfoBody(TypedDict, total=False):
    """获取微盘文件信息的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        file_id: 微盘文件 ID，协议字段 fileid，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]


class FileInfoResponse(StatusResponse):
    """获取微盘文件信息的返回字段.

    Attributes:
        file_info: 文件属性及元数据。
    """

    file_info: JSONValue = Field(None, description="file_info")


class FileListBody(TypedDict, total=False):
    """获取文件列表的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 空间spaceid，协议字段 spaceid，必填。
        father_id: 当前目录的fileid,根目录时为空间spaceid，协议字段 fatherid，必填。
        sort_type: 列表排序方式 1:名字升序；2:名字降序；3:大小升序；4:大小降序；5:修改时间升序；6:修改时间降序，必填。
        start: 首次填0, 后续填上一次请求返回的next_start，必填。
        limit: 分批拉取最大文件数, 不超过1000，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Required[Annotated[str, Field(alias="spaceid")]]
    father_id: Required[Annotated[str, Field(alias="fatherid")]]
    sort_type: Required[
        Annotated[IntOption[Literal[1, 2, 3, 4, 5, 6]], Field(ge=1, le=6)]
    ]
    start: Required[Annotated[int, Field(ge=0)]]
    limit: Required[Annotated[int, Field(ge=0, le=1000)]]


class FileListResponse(StatusResponse):
    """获取文件列表的返回字段.

    Attributes:
        has_more: true为列表还有内容, 需要继续分批拉取。
        next_start: 下次分批拉取对应的请求参数start值。
        file_list: 文件列表。
    """

    has_more: Optional[bool] = Field(
        None, description="true为列表还有内容, 需要继续分批拉取"
    )
    next_start: JSONValue = Field(None, description="下次分批拉取对应的请求参数start值")
    file_list: JSONValue = Field(None, description="文件列表")


class FileMoveBody(TypedDict, total=False):
    """移动文件的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        father_id: 当前目录的fileid,根目录时为空间spaceid，协议字段 fatherid，必填。
        replace: 目标目录存在同名文件时，传 True 覆盖，传 False 自动重命名移入的文件。
        file_id: 微盘文件 ID，协议字段 fileid，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    father_id: Required[Annotated[str, Field(alias="fatherid")]]
    replace: bool
    file_id: Required[Annotated[str, Field(alias="fileid", min_length=1)]]


class FileMoveResponse(StatusResponse):
    """移动文件的返回字段.

    Attributes:
        file_list: 移动文件的信息列表。
    """

    file_list: JSONValue = Field(None, description="移动文件的信息列表")


class FileRenameBody(TypedDict, total=False):
    """重命名文件的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        file_id: 微盘文件 ID，协议字段 fileid，必填。
        new_name: 重命名后的文件名，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]
    new_name: Required[str]


class FileRenameResponse(StatusResponse):
    """重命名文件的返回字段.

    Attributes:
        file: 重命名后的文件信息。
    """

    file: JSONValue = Field(None, description="file")


class FileSecureSettingBody(TypedDict, total=False):
    """修改文件安全设置的 JSON 业务字段.

    Attributes:
        file_id: 微盘文件 ID，协议字段 fileid，必填。
        watermark: 文件水印设置。
    """

    file_id: Required[Annotated[str, Field(alias="fileid")]]
    watermark: DriveWatermark


class FileSettingBody(TypedDict, total=False):
    """设置微盘文件的分享权限的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        file_id: 微盘文件 ID，协议字段 fileid，必填。
        auth_scope: 权限范围：1:指定人 2:企业内 3:企业外，必填。
        auth: 传 1 允许浏览和下载。专业版企业对普通文档可传 4 仅允许预览，省略则保持原权限。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]
    auth_scope: Required[IntOption[Literal[1, 2, 3]]]
    auth: IntOption[Literal[1, 4]]


class FileShareBody(TypedDict, total=False):
    """获取分享链接的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        file_id: 微盘文件 ID，协议字段 fileid，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    file_id: Required[Annotated[str, Field(alias="fileid")]]


class FileShareResponse(StatusResponse):
    """获取分享链接的返回字段.

    Attributes:
        share_url: 分享文件的链接。
    """

    share_url: Optional[str] = Field(None, description="分享文件的链接")


class FileUploadBody(TypedDict, total=False):
    """上传文件的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        space_id: 未传 selected_ticket 时必填。目标空间 ID，协议字段 spaceid。
        father_id: 未传 selected_ticket 时必填。父目录 ID，根目录使用空间 ID，协议字段 fatherid。
        file_name: 文件名字，必填。
        file_base64_content: 文件内容base64（注意：只需要填入文件内容的Base64，不需要添加任何如："data:application/x-javascript;base64" 的数据类型描述信息），必填。
        selected_ticket: 客户端选择操作产生的临时票据。
    """

    user_id: Annotated[str, Field(alias="userid")]
    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    file_name: Required[str]
    file_base64_content: Required[str]
    selected_ticket: str


class FileUploadFinishBody(TypedDict, total=False):
    """分块上传完成的 JSON 业务字段.

    Attributes:
        upload_key: 文件上传凭证。不命中秒传时返回，作为file_upload_part参数，必填。
    """

    upload_key: Required[str]


class FileUploadFinishResponse(StatusResponse):
    """分块上传完成的返回字段.

    Attributes:
        file_id: 微盘文件 ID，协议字段 fileid。
    """

    file_id: Optional[str] = Field(None, alias="fileid", description="文件fileid")


class FileUploadInitBody(TypedDict, total=False):
    """分块上传初始化的 JSON 业务字段.

    Attributes:
        space_id: 空间spaceid，协议字段 spaceid。
        father_id: 当前目录的fileid，根目录时为空间spaceid，协议字段 fatherid。
        selected_ticket: 返回的selectedTicket。若填此参数，则不需要填`spaceid`/`fatherid`。
        file_name: 文件名字，必填。
        size: 文件大小。最大支持20G，必填。
        block_sha: 文件分块累积sha值，按分块顺序填入数组，必填。
        skip_push_card: 文件创建完成时是否推送企业微信卡片。默认false，即默认推送卡片。
    """

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    selected_ticket: str
    file_name: Required[str]
    size: Required[UInt64]
    block_sha: Required[list[str]]
    skip_push_card: bool


class FileUploadInitResponse(StatusResponse):
    """分块上传初始化的返回字段.

    Attributes:
        hit_exist: 是否命中秒传。
        upload_key: 文件上传凭证。
        file_id: 微盘文件 ID，协议字段 fileid。
    """

    hit_exist: Optional[bool] = Field(None, description="是否命中秒传")
    upload_key: Optional[str] = Field(None, description="文件上传凭证")
    file_id: Optional[str] = Field(None, alias="fileid", description="文件fileid")


class FileUploadPartBody(TypedDict, total=False):
    """分块上传文件的 JSON 业务字段.

    Attributes:
        upload_key: 文件上传凭证。不命中秒传时返回，作为file_upload_part参数，必填。
        index: 文件分块号。文件内容按2M分块，从1开始，必填。
        file_base64_content: 分块的文件内容base64。（注意：只需要填入文件内容的Base64，不需要添加任何如："data:application/x-javascript;base64" 的数据类型描述信息），必填。
    """

    upload_key: Required[str]
    index: Required[int]
    file_base64_content: Required[str]


class FileUploadResponse(StatusResponse):
    """上传文件的返回字段.

    Attributes:
        file_id: 新建文件的fielid，协议字段 fileid。
    """

    file_id: Optional[str] = Field(None, alias="fileid", description="新建文件的fielid")


class GetFilePermissionBody(TypedDict, total=False):
    """获取文件权限信息的 JSON 业务字段.

    Attributes:
        file_id: 微盘文件 ID，协议字段 fileid，必填。
    """

    file_id: Required[Annotated[str, Field(alias="fileid")]]


class GetFilePermissionResponse(StatusResponse):
    """获取文件权限信息的返回字段.

    Attributes:
        share_range: 文件分享设置。
        secure_setting: 文件安全配置。
        inherit_father_auth: 从文件父路径继承的权限。
        file_member_list: 查询fileid为文档时返回，为文档所在目录成员，以及其他授权列表。
        watermark: 水印相关设置（除show_visitor_name字段外，其余字段仅文档可设置）。
    """

    share_range: Optional[JSONObject] = Field(None, description="文件分享设置")
    secure_setting: Optional[JSONObject] = Field(None, description="文件安全配置")
    inherit_father_auth: Optional[JSONObject] = Field(
        None, description="从文件父路径继承的权限"
    )
    file_member_list: JSONValue = Field(
        None, description="查询fileid为文档时返回，为文档所在目录成员，以及其他授权列表"
    )
    watermark: Optional[JSONObject] = Field(
        None,
        description="水印相关设置（除show_visitor_name字段外，其余字段仅文档可设置）",
    )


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

    space_id: JSONValue = Field(None, alias="spaceid", description="空间id")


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

    space_info: JSONValue = Field(None, description="space_info")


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
        share_url_no_approve_default_auth: 邀请链接默认权限。1:仅浏览（可下载）2:可编辑 4:可预览（仅专业版企业可设置）；如果不填充此字段为保持原有状态。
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
    share_url_no_approve_default_auth: IntOption[Literal[1, 2, 4]]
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

    space_share_url: JSONValue = Field(None, description="邀请链接")
