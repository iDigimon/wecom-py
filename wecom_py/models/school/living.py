"""企业微信 school.living 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class GetLivingInfoResponse(StatusResponse):
    """获取直播详情的返回字段.

    Attributes:
        living_info: 直播信息。
    """

    living_info: Optional[JSONObject] = Field(None, description="直播信息")


class GetUnwatchStatBody(TypedDict, total=False):
    """获取未观看直播统计的 JSON 业务字段.

    Attributes:
        living_id: 直播id，协议字段 livingid，必填。
        next_key: 上一次调用时返回的next_key，初次调用可以填"0"。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_key: str


class GetUnwatchStatResponse(StatusResponse):
    """获取未观看直播统计的返回字段.

    Attributes:
        ending: 是否结束。
        next_key: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
        stat_info: 统计信息列表。
    """

    ending: Optional[StrictInt] = Field(None, description="是否结束")
    next_key: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    stat_info: Optional[JSONObject] = Field(None, description="统计信息列表")


class GetUnwatchStatV2Body(TypedDict, total=False):
    """获取未观看直播统计V2的 JSON 业务字段.

    Attributes:
        living_id: 直播id，协议字段 livingid，必填。
        next_cursor: 上一次调用时返回的next_cursor，初次调用可以填"0"。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_cursor: str


class GetUnwatchStatV2Response(StatusResponse):
    """获取未观看直播统计V2的返回字段.

    Attributes:
        has_more: 是否结束。
        next_cursor: 当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取。
        stat_info: 统计信息列表。
    """

    has_more: Optional[StrictInt] = Field(None, description="是否结束")
    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取",
    )
    stat_info: Optional[JSONObject] = Field(None, description="统计信息列表")


class GetWatchStatBody(TypedDict, total=False):
    """获取观看直播统计的 JSON 业务字段.

    Attributes:
        living_id: 直播的id，协议字段 livingid，必填。
        next_key: 上一次调用时返回的next_key，初次调用可以填"0"。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_key: str


class GetWatchStatResponse(StatusResponse):
    """获取观看直播统计的返回字段.

    Attributes:
        ending: 是否结束。
        next_key: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
        stat_infoes: 统计信息列表。
    """

    ending: Optional[StrictInt] = Field(None, description="是否结束")
    next_key: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    stat_infoes: Optional[JSONObject] = Field(None, description="统计信息列表")


class GetWatchStatV2Body(TypedDict, total=False):
    """获取观看直播统计V2的 JSON 业务字段.

    Attributes:
        living_id: 直播的id，协议字段 livingid，必填。
        next_cursor: 上一次调用时返回的next_cursor，初次调用可以填"0"。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_cursor: str


class GetWatchStatV2Response(StatusResponse):
    """获取观看直播统计V2的返回字段.

    Attributes:
        has_more: 是否结束。
        next_cursor: 当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取。
        stat_info: 统计信息列表。
    """

    has_more: Optional[StrictInt] = Field(None, description="是否结束")
    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个cursor值，如果下次调用带上该值则从该cursor值往后拉，用于实现分页拉取",
    )
    stat_info: Optional[JSONObject] = Field(None, description="统计信息列表")
