"""企业微信 living 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    max_utf8_bytes,
)
from ..core.models import StatusResponse as StatusResponse


class LiveActivity(RequestFields, total=False):
    """活动直播的详情.

    Attributes:
        description: 活动说明。
        image_list: 活动图片列表。
    """

    description: str
    image_list: list[str]


class CancelBody(TypedDict, total=False):
    """取消预约直播的 JSON 业务字段.

    Attributes:
        living_id: 直播id，仅允许取消预约状态下的直播id，协议字段 livingid，必填。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]


class CreateBody(TypedDict, total=False):
    """创建预约直播的 JSON 业务字段.

    Attributes:
        anchor_user_id: 直播发起者的userid，协议字段 anchor_userid，必填。
        theme: 直播的标题，最多支持20个utf8字符，必填。
        living_start: 直播开始时间的unix时间戳，必填。
        living_duration: 直播持续时长，必填。
        description: 直播的简介，最多支持100个utf8字符，仅对“通用直播”、“小班课”、“大班课”和“企业培训”生效，“活动直播”简介通过activity_detail.description控制。
        type: 直播的类型，0：通用直播，1：小班课，2：大班课，3：企业培训，4：活动直播，默认 0。其中大班课和小班课仅k12学校和IT行业类型能够发起。
        agent_id: 企业应用标识，协议字段 agentid。
        remind_time: 指定直播开始前多久提醒用户，相对于living_start前的秒数，默认为0。
        activity_cover_media_id: 活动直播特定参数，直播间封面图的mediaId，协议字段 activity_cover_mediaid。
        activity_share_media_id: 活动直播特定参数，直播分享卡片图的mediaId，协议字段 activity_share_mediaid。
        activity_detail: 活动直播特定参数，活动直播详情信息。
    """

    anchor_user_id: Required[Annotated[str, Field(alias="anchor_userid")]]
    theme: Required[str]
    living_start: Required[int]
    living_duration: Required[int]
    description: str
    type: IntOption[Literal[0, 1, 2, 3, 4]]
    agent_id: Annotated[int, Field(alias="agentid")]
    remind_time: int
    activity_cover_media_id: Annotated[str, Field(alias="activity_cover_mediaid")]
    activity_share_media_id: Annotated[str, Field(alias="activity_share_mediaid")]
    activity_detail: LiveActivity


class CreateResponse(StatusResponse):
    """创建预约直播的返回字段.

    Attributes:
        living_id: 直播id，通过此id可调用“进入直播”接口(包括小程序接口和JS-SDK接口)，以实现主播到点后的开播操作，以及观众进入直播详情预约和观看直播，协议字段 livingid。
    """

    living_id: Optional[str] = Field(
        None,
        alias="livingid",
        description="直播id，通过此id可调用“进入直播”接口(包括小程序接口和JS-SDK接口)，以实现主播到点后的开播操作，以及观众进入直播详情预约和观看直播",
    )


class DeleteReplayDataBody(TypedDict, total=False):
    """删除直播回放的 JSON 业务字段.

    Attributes:
        living_id: 直播id，协议字段 livingid，必填。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]


class GetLivingCodeBody(TypedDict, total=False):
    """获取在微信中观看直播及回放的凭证的 JSON 业务字段.

    Attributes:
        living_id: 直播id，协议字段 livingid，必填。
        open_id: 微信用户的openid，协议字段 openid，必填。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    open_id: Required[Annotated[str, Field(alias="openid")]]


class GetLivingCodeResponse(StatusResponse):
    """获取在微信中观看直播及回放的凭证的返回字段.

    Attributes:
        living_code: 微信观看直播凭证，5分钟内可以重复使用，且仅能在微信上使用。
    """

    living_code: Optional[str] = Field(
        None, description="微信观看直播凭证，5分钟内可以重复使用，且仅能在微信上使用"
    )


class GetLivingInfoResponse(StatusResponse):
    """获取直播详情的返回字段.

    Attributes:
        living_info: 直播信息。
    """

    living_info: Optional[JSONObject] = Field(None, description="直播信息")


class GetLivingShareInfoBody(TypedDict, total=False):
    """获取跳转小程序商城的直播观众信息的 JSON 业务字段.

    Attributes:
        ww_share_code: “推广产品”直播观众跳转小程序商城时会在小程序path中带上ww_share_code=xxxxx参数，ww_share_code五分钟内有效，必填。
    """

    ww_share_code: Required[str]


class GetLivingShareInfoResponse(StatusResponse):
    """获取跳转小程序商城的直播观众信息的返回字段.

    Attributes:
        living_id: 直播id，协议字段 livingid。
        viewer_user_id: 观众的userid，观众为企业内部成员时返回，协议字段 viewer_userid。
        viewer_external_user_id: 观众的external_userid，观众为非企业内部成员时返回，协议字段 viewer_external_userid。
        invitor_user_id: 邀请人的userid，邀请人为企业内部成员时返回（观众首次进入直播时，其使用的直播卡片/二维码所对应的分享人），协议字段 invitor_userid。
        invitor_external_user_id: 邀请人的external_userid，邀请人为非企业内部成员时返回 （观众首次进入直播时，其使用的直播卡片/二维码所对应的分享人），协议字段 invitor_external_userid。
    """

    living_id: Optional[str] = Field(None, alias="livingid", description="直播id")
    viewer_user_id: Optional[str] = Field(
        None,
        alias="viewer_userid",
        description="观众的userid，观众为企业内部成员时返回",
    )
    viewer_external_user_id: Optional[str] = Field(
        None,
        alias="viewer_external_userid",
        description="观众的external_userid，观众为非企业内部成员时返回",
    )
    invitor_user_id: Optional[str] = Field(
        None,
        alias="invitor_userid",
        description="邀请人的userid，邀请人为企业内部成员时返回（观众首次进入直播时，其使用的直播卡片/二维码所对应的分享人）",
    )
    invitor_external_user_id: Optional[str] = Field(
        None,
        alias="invitor_external_userid",
        description="邀请人的external_userid，邀请人为非企业内部成员时返回 （观众首次进入直播时，其使用的直播卡片/二维码所对应的分享人）",
    )


class GetUserAllLivingIdBody(TypedDict, total=False):
    """获取老师直播ID列表的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
        limit: 每次拉取的数据量，默认值和最大值都为100。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    limit: Annotated[int, Field(le=100)]


class GetUserAllLivingIdResponse(StatusResponse):
    """获取老师直播ID列表的返回字段.

    Attributes:
        next_cursor: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页。
        living_id_list: 直播ID列表，协议字段 livingid_list。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    living_id_list: Optional[list[str]] = Field(
        None, alias="livingid_list", description="直播ID列表"
    )


class GetUserLivingIdBody(TypedDict, total=False):
    """获取成员直播ID列表的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        begin_time: 开始时间，最长只能拉取180天前数据。只能取到2020-04-23日后数据，必填。
        end_time: 结束时间，时间跨度不超过180天，必填。
        next_key: 上一次调用时返回的next_key，初次调用可以填"0"。
        limit: 每次拉取的数据量，默认值和最大值都为100。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    begin_time: Required[int]
    end_time: Required[int]
    next_key: str
    limit: Annotated[int, Field(le=100)]


class GetUserLivingIdResponse(StatusResponse):
    """获取成员直播ID列表的返回字段.

    Attributes:
        ending: 是否结束。
        next_key: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
        living_id_list: 直播ID列表，协议字段 livingid_list。
    """

    ending: Optional[StrictInt] = Field(None, description="是否结束")
    next_key: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    living_id_list: Optional[list[str]] = Field(
        None, alias="livingid_list", description="直播ID列表"
    )


class GetWatchStatBody(TypedDict, total=False):
    """获取直播观看明细的 JSON 业务字段.

    Attributes:
        living_id: 直播的id，协议字段 livingid，必填。
        next_key: 上一次调用时返回的next_key，初次调用可以填"0"。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    next_key: str


class GetWatchStatResponse(StatusResponse):
    """获取直播观看明细的返回字段.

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


class ModifyBody(TypedDict, total=False):
    """修改预约直播的 JSON 业务字段.

    Attributes:
        living_id: 直播id，仅允许修改预约状态下的直播id，协议字段 livingid，必填。
        theme: 直播的标题，最多支持60个字节。
        living_start: 直播开始时间的unix时间戳。
        living_duration: 直播持续时长。
        description: 直播的简介，最多支持300个字节。
        type: 直播的类型，0：通用直播，1：小班课，2：大班课，3：企业培训，4：活动直播。其中大班课和小班课仅k12学校和IT行业类型能够发起。
        remind_time: 指定直播开始前多久提醒用户，相对于living_start前的秒数，默认为0。
    """

    living_id: Required[Annotated[str, Field(alias="livingid")]]
    theme: Annotated[str, max_utf8_bytes(60)]
    living_start: int
    living_duration: int
    description: Annotated[str, max_utf8_bytes(300)]
    type: IntOption[Literal[0, 1, 2, 3, 4]]
    remind_time: int
