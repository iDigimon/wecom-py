"""企业微信 tag 数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject
from ..core.models import StatusResponse as StatusResponse


class AddTagUsersBody(TypedDict, total=False):
    """增加标签成员的 JSON 业务字段.

    Attributes:
        tag_id: 标签ID，协议字段 tagid，必填。
        user_list: 企业成员ID列表，注意：userlist、partylist不能同时为空，单次请求个数不超过1000，协议字段 userlist。
        party_list: 企业部门ID列表，注意：userlist、partylist不能同时为空，单次请求个数不超过100，协议字段 partylist。
    """

    tag_id: Required[Annotated[int, Field(alias="tagid")]]
    user_list: Annotated[list[str], Field(alias="userlist", max_length=1000)]
    party_list: Annotated[list[int], Field(alias="partylist", max_length=100)]


class CreateBody(TypedDict, total=False):
    """创建标签的 JSON 业务字段.

    Attributes:
        tag_name: 标签名称，长度限制为32个字以内（汉字或英文字母），标签名不可与其他标签重名，协议字段 tagname，必填。
        tag_id: 标签id，非负整型，指定此参数时新增的标签会生成对应的标签id，不指定时则以目前最大的id自增，协议字段 tagid。
    """

    tag_name: Required[Annotated[str, Field(alias="tagname")]]
    tag_id: Annotated[int, Field(alias="tagid")]


class CreateResponse(StatusResponse):
    """创建标签的返回字段.

    Attributes:
        tag_id: 标签id，协议字段 tagid。
    """

    tag_id: Optional[Union[StrictInt, str]] = Field(
        None, alias="tagid", description="标签id"
    )


class DelTagUsersBody(TypedDict, total=False):
    """删除标签成员的 JSON 业务字段.

    Attributes:
        tag_id: 标签ID，协议字段 tagid，必填。
        user_list: 企业成员ID列表，注意：userlist、partylist不能同时为空，单次请求长度不超过1000，协议字段 userlist。
        party_list: 企业部门ID列表，注意：userlist、partylist不能同时为空，单次请求长度不超过100，协议字段 partylist。
    """

    tag_id: Required[Annotated[int, Field(alias="tagid")]]
    user_list: Annotated[list[str], Field(alias="userlist", max_length=1000)]
    party_list: Annotated[list[int], Field(alias="partylist", max_length=100)]


class GetResponse(StatusResponse):
    """获取标签成员的返回字段.

    Attributes:
        tag_name: 标签名，协议字段 tagname。
        user_list: 标签中包含的成员列表，协议字段 userlist。
        party_list: 标签中包含的部门id列表，协议字段 partylist。
    """

    tag_name: Optional[str] = Field(None, alias="tagname", description="标签名")
    user_list: Optional[list[JSONObject]] = Field(
        None, alias="userlist", description="标签中包含的成员列表"
    )
    party_list: Optional[list[StrictInt]] = Field(
        None, alias="partylist", description="标签中包含的部门id列表"
    )


class ListResponse(StatusResponse):
    """获取标签列表的返回字段.

    Attributes:
        tag_list: 标签列表，协议字段 taglist。
    """

    tag_list: Optional[list[JSONObject]] = Field(
        None, alias="taglist", description="标签列表"
    )


class UpdateBody(TypedDict, total=False):
    """更新标签名字的 JSON 业务字段.

    Attributes:
        tag_id: 标签ID，协议字段 tagid，必填。
        tag_name: 标签名称，长度限制为32个字（汉字或英文字母），标签不可与其他标签重名，协议字段 tagname，必填。
    """

    tag_id: Required[Annotated[int, Field(alias="tagid")]]
    tag_name: Required[Annotated[str, Field(alias="tagname")]]


class TagUsersResponse(StatusResponse):
    """增加或删除标签成员的结果.

    Attributes:
        invalid_list: 用竖线分隔的无效成员账号，协议字段 invalidlist。
        invalid_party: 无效部门 ID 列表，协议字段 invalidparty。
    """

    invalid_list: Optional[str] = Field(
        None, alias="invalidlist", description="用竖线分隔的无效成员账号"
    )
    invalid_party: Optional[list[int]] = Field(
        None, alias="invalidparty", description="无效部门 ID 列表"
    )
