"""家长通讯录的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    JSONObject,
    RequestFields,
    StatusResponse,
    max_utf8_bytes,
)


class Child(RequestFields, total=False):
    """家长关联的学生.

    Attributes:
        student_userid: 必填。学生 UserID。
        relation: 与学生的关系。
    """

    student_userid: Required[str]
    relation: str


class Parent(RequestFields, total=False):
    """批量维护的家长信息.

    Attributes:
        parent_userid: 必填。家长 UserID。
        new_parent_userid: 更新后的家长标识。
        mobile: 家长手机号。
        to_invite: 是否发送邀请。
        children: 关联学生及关系。
    """

    parent_userid: Required[str]
    new_parent_userid: str
    mobile: str
    to_invite: bool
    children: list[Child]


class BatchCreateParentBody(TypedDict, total=False):
    """批量创建家长的 JSON 业务字段.

    Attributes:
        parents: 家长列表，每次最多100个，必填。
    """

    parents: Required[list[Parent]]


class BatchCreateParentResponse(StatusResponse):
    """批量创建家长的返回字段.

    Attributes:
        result_list: 失败列表。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="失败列表")


class BatchDeleteParentBody(TypedDict, total=False):
    """批量删除家长的 JSON 业务字段.

    Attributes:
        user_id_list: 家长的userid列表，每次最多100个，协议字段 useridlist，必填。
    """

    user_id_list: Required[
        Annotated[list[str], Field(alias="useridlist", max_length=100)]
    ]


class BatchDeleteParentResponse(StatusResponse):
    """批量删除家长的返回字段.

    Attributes:
        result_list: 批量操作结果。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="批量操作结果")


class BatchUpdateParentBody(TypedDict, total=False):
    """批量更新家长的 JSON 业务字段.

    Attributes:
        parents: 家长列表，每次最多100个。
    """

    parents: Annotated[list[Parent], Field(max_length=100)]


class BatchUpdateParentResponse(StatusResponse):
    """批量更新家长的返回字段.

    Attributes:
        result_list: 失败的学生列表。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="失败的学生列表")


class CreateParentBody(TypedDict, total=False):
    """创建家长的 JSON 业务字段.

    Attributes:
        parent_user_id: 家长UserID。学校内必须唯一，可以与企业通讯录内成员UserID相同。不区分大小写，长度为1~64个字节。只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 parent_userid，必填。
        mobile: 家长手机号，必填。
        to_invite: 是否发起邀请，默认为true，仅验证的学校才能发起邀请。
        children: 家长的孩子列表，最多10，必填。
    """

    parent_user_id: Required[
        Annotated[str, Field(alias="parent_userid"), max_utf8_bytes(64)]
    ]
    mobile: Required[str]
    to_invite: bool
    children: Required[list[Child]]


class ListParentResponse(StatusResponse):
    """获取部门家长详情的返回字段.

    Attributes:
        parents: 学生关联的家长信息。
    """

    parents: Optional[list[JSONObject]] = Field(None, description="parents")


class UpdateParentBody(TypedDict, total=False):
    """更新家长的 JSON 业务字段.

    Attributes:
        parent_user_id: 家长UserID。学校内必须唯一。不区分大小写，长度为1~64个字节。只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 parent_userid，必填。
        new_parent_user_id: 更新的家长UserID。不能与已经存在的家长UserID相同。每个家长仅能更新一次，协议字段 new_parent_userid。
        mobile: 家长手机号。
        children: 家长的孩子列表，该字段是全量更新，如果孩子列表为空则忽略该字段，最多10个。
    """

    parent_user_id: Required[
        Annotated[str, Field(alias="parent_userid"), max_utf8_bytes(64)]
    ]
    new_parent_user_id: Annotated[str, Field(alias="new_parent_userid")]
    mobile: str
    children: list[Child]
