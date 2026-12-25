"""企业微信 exmail.public_mail 数据模型."""

from typing import Annotated, Any, List, Mapping, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONObject, RequestFields, UInt32
from ...core.models import StatusResponse as StatusResponse
from .recipients import Addresses, Organizations, has_recipients


class MailAuthCode(RequestFields, total=False):
    """邮箱授权码信息.

    Attributes:
        remark: 授权码的备注。
    """

    remark: str


class CreateBody(TypedDict, total=False):
    """创建公共邮箱的 JSON 业务字段.

    Attributes:
        email: 公共邮箱地址，必填。
        name: 公共邮箱名称，不多于64个字符或32个汉字，不得与其他公共邮箱重名，必填。
        user_id_list: 有权限使用公共邮箱的成员列表。userid_list、department_list、taglist不能同时为空，协议字段 userid_list。
        department_list: 有权限使用公共邮箱的列表。
        tag_list: 有权限使用公共邮箱的列表。
        create_auth_code: 是否创建客户端专用密码，0表示否，1表示是，默认0。客户端专用密码只会显示一次，请在客户端中输入该密码进行验证，每次生成的密码皆可使用，请勿告诉他人。
        auth_code_info: 公共邮箱授权码配置。
    """

    email: Required[str]
    name: Required[str]
    user_id_list: Annotated[Addresses, Field(alias="userid_list")]
    department_list: Organizations
    tag_list: Organizations
    create_auth_code: BinaryFlag
    auth_code_info: MailAuthCode


class CreateResponse(StatusResponse):
    """创建公共邮箱的返回字段.

    Attributes:
        id: 公共邮箱ID。
        auth_code_id: 客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码。
        auth_code: 客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储。
    """

    id: Optional[int] = Field(None, description="公共邮箱ID")
    auth_code_id: Optional[int] = Field(
        None,
        description="客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码",
    )
    auth_code: Optional[str] = Field(
        None,
        description="客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储",
    )


class DeleteAuthCodeBody(TypedDict, total=False):
    """删除客户端专用密码的 JSON 业务字段.

    Attributes:
        id: 公共邮箱ID，必填。
        auth_code_id: 客户端专用密码ID，必填。
    """

    id: Required[UInt32]
    auth_code_id: Required[UInt32]


class DeleteBody(TypedDict, total=False):
    """删除公共邮箱的 JSON 业务字段.

    Attributes:
        id: 公共邮箱ID，必填。
    """

    id: Required[UInt32]


class GetAuthCodeListBody(TypedDict, total=False):
    """获取客户端专用密码列表的 JSON 业务字段.

    Attributes:
        id: 公共邮箱ID，必填。
    """

    id: Required[UInt32]


class GetAuthCodeListResponse(StatusResponse):
    """获取客户端专用密码列表的返回字段.

    Attributes:
        auth_code_list: 公共邮箱授权码列表。
    """

    auth_code_list: Optional[list[JSONObject]] = Field(
        None, description="auth_code_list"
    )


class GetBody(TypedDict, total=False):
    """获取公共邮箱详情的 JSON 业务字段.

    Attributes:
        id_list: 公共邮箱ID列表，必填。
    """

    id_list: Required[list[int]]


class GetResponse(StatusResponse):
    """获取公共邮箱详情的返回字段.

    Attributes:
        list: 符合条件的公共邮箱记录。
    """

    list: Optional[List[JSONObject]] = Field(None, description="list")


class SearchResponse(StatusResponse):
    """模糊搜索公共邮箱的返回字段.

    Attributes:
        list: 符合条件的公共邮箱记录。
    """

    list: Optional[List[JSONObject]] = Field(None, description="list")


class UpdateBody(TypedDict, total=False):
    """更新公共邮箱的 JSON 业务字段.

    Attributes:
        id: 公共邮箱ID，必填。
        name: 公共邮箱名称，不多于64个字符或32个汉字，不得与其他公共邮箱重名。
        user_id_list: 有权限使用公共邮箱的成员列表，不传则不变，传空为清空。userid_list、department_list、tag_list不能同时为空（使用成员不允许全部清空），协议字段 userid_list。
        department_list: 有权限使用公共邮箱的部门列表，不传则不变，传空为清空。
        tag_list: 有权限使用公共邮箱的标签列表，不传则不变，传空为清空。
        alias_list: 邮箱别名。长度6~64个字节，且为有效的企业邮箱格式。企业内必须唯一，最多可设置5个别名。更新时为覆盖式更新。传空结构或传空数组会清空当前邮箱别名。
        create_auth_code: 是否为公共邮箱创建授权码。
        auth_code_info: 公共邮箱授权码配置。
    """

    id: Required[UInt32]
    name: str
    user_id_list: Annotated[Addresses, Field(alias="userid_list")]
    department_list: Organizations
    tag_list: Organizations
    alias_list: Addresses
    create_auth_code: UInt32
    auth_code_info: MailAuthCode


class UpdateResponse(StatusResponse):
    """更新公共邮箱的返回字段.

    Attributes:
        auth_code_id: 客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码。
        auth_code: 客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储。
    """

    auth_code_id: Optional[int] = Field(
        None,
        description="客户端专用密码ID，仅当设置创建客户端专用密码的时候返回，后续可通过接口删除客户端专用密码",
    )
    auth_code: Optional[str] = Field(
        None,
        description="客户端专用密码, 仅当设置创建客户端专用密码的时候返回，该客户端专用密码仅会返回一次，请妥善存储",
    )


def _check_create(body: Mapping[str, Any]) -> None:
    """检查初始成员范围.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    members = ("userid_list", "department_list", "tag_list")
    if not has_recipients(body, members):
        raise ValueError("At least one recipient is required")


def _check_update(body: Mapping[str, Any]) -> None:
    """防止同时清空公共邮箱的全部使用者.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    members = ("userid_list", "department_list", "tag_list")
    if all(key in body for key in members) and not has_recipients(body, members):
        raise ValueError("At least one recipient is required")
