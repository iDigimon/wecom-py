"""企业微信 report.resident 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class CategoryStatisticBody(TypedDict, total=False):
    """获取上报事件分类统计的 JSON 业务字段.

    Attributes:
        category_id: 分类ID，不传此字段，能拉取到所有一级分类的数据，然后传一级分类的category_id能拉取到该一级分类下的所有二级分类的数据。
    """

    category_id: str


class CategoryStatisticResponse(StatusResponse):
    """获取上报事件分类统计的返回字段.

    Attributes:
        dashboard_list: 分类统计看板列表。
    """

    dashboard_list: Optional[list[JSONObject]] = Field(
        None, description="dashboard_list"
    )


class GetCorpStatusBody(TypedDict, total=False):
    """获取单位居民上报数据统计的 JSON 业务字段.

    Attributes:
        grid_id: 网格id，不传的话获取整个企业的概况。
    """

    grid_id: str


class GetCorpStatusResponse(StatusResponse):
    """获取单位居民上报数据统计的返回字段.

    Attributes:
        processing: 办理中。
        added_today: 今日上报。
        solved_today: 今日办结。
        pending: 待受理。
        total_case: 累计上报。
        total_accepted: 累计受理。
        total_solved: 累计办结。
    """

    processing: Optional[StrictInt] = Field(None, description="办理中")
    added_today: Optional[StrictInt] = Field(None, description="今日上报")
    solved_today: Optional[StrictInt] = Field(None, description="今日办结")
    pending: Optional[StrictInt] = Field(None, description="待受理")
    total_case: Optional[StrictInt] = Field(None, description="累计上报")
    total_accepted: Optional[StrictInt] = Field(None, description="累计受理")
    total_solved: Optional[StrictInt] = Field(None, description="累计办结")


class GetGridInfoResponse(StatusResponse):
    """获取配置的网格及网格负责人的返回字段.

    Attributes:
        grid_list: 业务网格列表。
    """

    grid_list: Optional[list[JSONObject]] = Field(None, description="grid_list")


class GetOrderInfoBody(TypedDict, total=False):
    """获取居民上报的事件详情信息的 JSON 业务字段.

    Attributes:
        order_id: 工单id，支持通过工单id直接查询某工单，此参数不为空的话，其他参数无效，必填。
    """

    order_id: Required[str]


class GetOrderInfoResponse(StatusResponse):
    """获取居民上报的事件详情信息的返回字段.

    Attributes:
        order_info: 上报工单详情。
    """

    order_info: Optional[JSONObject] = Field(None, description="order_info")


class GetOrderListBody(TypedDict, total=False):
    """获取居民上报事件列表的 JSON 业务字段.

    Attributes:
        begin_create_time: 时间戳，筛选返回begin_create_time之后新创建的上报。
        begin_modify_time: 时间戳，筛选返回begin_modify_time之后新修改的上报。
        cursor: 翻页参数，首次查询为空，如果查询条件有变更，需要将这个字段置空。
        limit: 单页单数，如果不填，默认20条，最大50。
    """

    begin_create_time: int
    begin_modify_time: int
    cursor: str
    limit: Annotated[int, Field(le=50)]


class GetOrderListResponse(StatusResponse):
    """获取居民上报事件列表的返回字段.

    Attributes:
        next_cursor: 获取下一页数据的凭据，为空字符串代表是最后一页。
        order_list: 满足查询条件的工单列表。
    """

    next_cursor: Optional[str] = Field(
        None, description="获取下一页数据的凭据，为空字符串代表是最后一页"
    )
    order_list: Optional[list[JSONObject]] = Field(None, description="order_list")


class GetUserStatusBody(TypedDict, total=False):
    """获取个人居民上报数据统计的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetUserStatusResponse(StatusResponse):
    """获取个人居民上报数据统计的返回字段.

    Attributes:
        processing: 办理中。
        added_today: 今日上报。
        solved_today: 今日办结。
        pending: 待受理。
    """

    processing: Optional[StrictInt] = Field(None, description="办理中")
    added_today: Optional[StrictInt] = Field(None, description="今日上报")
    solved_today: Optional[StrictInt] = Field(None, description="今日办结")
    pending: Optional[StrictInt] = Field(None, description="待受理")
