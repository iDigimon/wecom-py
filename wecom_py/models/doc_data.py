"""企业微信 doc_data 数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictBool, StrictInt
from typing_extensions import TypedDict

from ..core.models import JSONObject, StatusResponse


class GetAuthInfoResponse(StatusResponse):
    """获取文件内容存档授权信息的返回字段.

    Attributes:
        status: 授权状态，1-试用中。
        auth_scope: 获准存档的成员、部门和标签范围。
        begin_time: 如果授权状态status=1，该字段表示试用开始时间。
        end_time: 如果授权状态status=1，该字段表示企业试用到期时间。
        auth_user_count: 企业授权存档范围的去重人数。
    """

    status: Optional[StrictInt] = Field(None, description="授权状态，1-试用中")
    auth_scope: Optional[JSONObject] = Field(None, description="auth_scope")
    begin_time: Optional[StrictInt] = Field(
        None, description="如果授权状态status=1，该字段表示试用开始时间"
    )
    end_time: Optional[StrictInt] = Field(
        None, description="如果授权状态status=1，该字段表示企业试用到期时间"
    )
    auth_user_count: Optional[StrictInt] = Field(
        None, description="企业授权存档范围的去重人数"
    )


class GetAuthUserListBody(TypedDict, total=False):
    """获取文件内容存档授权成员列表的 JSON 业务字段.

    Attributes:
        cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
        limit: 本次查询返回的最大条数。不超过1000，默认200条。
    """

    cursor: str
    limit: Annotated[int, Field(le=1000)]


class GetAuthUserListResponse(StatusResponse):
    """获取文件内容存档授权成员列表的返回字段.

    Attributes:
        auth_user_list: 生效成员列表，详见**AuthUser。
        next_cursor: 下一次查询时使用，将值填到请求包的cursor字段中。
        has_more: 是否还有更多未拉取的数据，1：是。
    """

    auth_user_list: Optional[list[JSONObject]] = Field(
        None, description="生效成员列表，详见**AuthUser"
    )
    next_cursor: Optional[str] = Field(
        None, description="下一次查询时使用，将值填到请求包的cursor字段中"
    )
    has_more: Optional[Union[StrictBool, StrictInt]] = Field(
        None, description="是否还有更多未拉取的数据，1：是"
    )
