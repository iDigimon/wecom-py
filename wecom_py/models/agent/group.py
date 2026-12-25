"""企业应用分组的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import TypedDict

from ...core.models import JSONObject, StatusResponse


class ListGroupResponse(StatusResponse):
    """获取企业应用分组列表的返回字段.

    Attributes:
        group_list: 所有应用分组列表，当grouplist size为0时，删除所有分组，协议字段 grouplist。
    """

    group_list: Optional[list[JSONObject]] = Field(
        None,
        alias="grouplist",
        description="所有应用分组列表，当grouplist size为0时，删除所有分组",
    )


class ReplaceGroupBody(TypedDict, total=False):
    """批量设置分组的 JSON 业务字段.

    Attributes:
        reset: 传 True 恢复默认分组排序，传 False 或省略时须提供 group_list。
        group_list: 完整的应用分组列表。传空列表删除所有分组，协议字段 grouplist。
    """

    reset: bool
    group_list: Annotated[list[JSONObject], Field(alias="grouplist")]
