"""企业微信 living 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.living import (
    CancelBody,
    CreateBody,
    CreateResponse,
    DeleteReplayDataBody,
    GetLivingCodeBody,
    GetLivingCodeResponse,
    GetLivingInfoResponse,
    GetLivingShareInfoBody,
    GetLivingShareInfoResponse,
    GetUserAllLivingIdBody,
    GetUserAllLivingIdResponse,
    GetUserLivingIdBody,
    GetUserLivingIdResponse,
    GetWatchStatBody,
    GetWatchStatResponse,
    ModifyBody,
)
from ..models.query import LivingIdParams
from . import WorkAPI


class LivingAPI(WorkAPI):
    """企业微信 living 资源."""

    def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel.

        该接口用于取消预约直播。

        https://developer.work.weixin.qq.com/document/path/93638

        Args:
            **fields: CancelBody 定义的关键字参数。
                living_id: 必填。直播id，仅允许取消预约状态下的直播id，协议字段 livingid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/cancel",
            json=self._checked_body(CancelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建预约直播。

        https://developer.work.weixin.qq.com/document/path/93637

        Args:
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                anchor_user_id: 必填。直播发起者的userid，协议字段 anchor_userid。
                theme: 必填。直播的标题，最多支持20个utf8字符。
                living_start: 必填。直播开始时间的unix时间戳。
                living_duration: 必填。直播持续时长。
                description: 直播的简介，最多支持100个utf8字符，仅对“通用直播”、“小班课”、“大班课”和“企业培训”生效，
                    “活动直播”简介通过activity_detail.description控制。
                type: 直播的类型，0：通用直播，1：小班课，2：大班课，3：企业培训，4：活动直播，默认 0。
                    其中大班课和小班课仅k12学校和IT行业类型能够发起。
                agent_id: 企业应用标识，协议字段 agentid。
                remind_time: 指定直播开始前多久提醒用户，相对于living_start前的秒数，默认为0。
                activity_cover_media_id: 活动直播特定参数，直播间封面图的mediaId，
                    协议字段 activity_cover_mediaid。
                activity_share_media_id: 活动直播特定参数，直播分享卡片图的mediaId，
                    协议字段 activity_share_mediaid。
                activity_detail: 活动直播特定参数，活动直播详情信息。可传 description、image_list。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    def delete_replay_data(
        self, **fields: Unpack[DeleteReplayDataBody]
    ) -> StatusResponse:
        """接口英文名：delete_replay_data.

        该接口用于删除直播回放。

        https://developer.work.weixin.qq.com/document/path/93743

        Args:
            **fields: DeleteReplayDataBody 定义的关键字参数。
                living_id: 必填。直播id，协议字段 livingid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/delete_replay_data",
            json=self._checked_body(DeleteReplayDataBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_living_code(
        self, **fields: Unpack[GetLivingCodeBody]
    ) -> GetLivingCodeResponse:
        """接口英文名：get_living_code.

        该接口用于获取在微信中观看直播及回放的凭证。

        https://developer.work.weixin.qq.com/document/path/93641

        Args:
            **fields: GetLivingCodeBody 定义的关键字参数。
                living_id: 必填。直播id，协议字段 livingid。
                open_id: 必填。微信用户的openid，协议字段 openid。

        Returns:
            GetLivingCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_living_code",
            json=self._checked_body(GetLivingCodeBody, fields),
            result_processor=response_parser(GetLivingCodeResponse),
        )

    @renamed_keywords(livingid="living_id")
    def get_living_info(self, *, living_id: str) -> GetLivingInfoResponse:
        """接口英文名：get_living_info.

        该接口用于获取直播详情。

        https://developer.work.weixin.qq.com/document/path/93635

        Args:
            living_id: 待查询直播的 ID。

        Returns:
            GetLivingInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/living/get_living_info",
            allow_retry=True,
            params=LivingIdParams(living_id=living_id).to_payload(),
            result_processor=response_parser(GetLivingInfoResponse),
        )

    def get_living_share_info(
        self, **fields: Unpack[GetLivingShareInfoBody]
    ) -> GetLivingShareInfoResponse:
        """接口英文名：get_living_share_info.

        该接口用于获取跳转小程序商城的直播观众信息。

        https://developer.work.weixin.qq.com/document/path/94442

        Args:
            **fields: GetLivingShareInfoBody 定义的关键字参数。
                ww_share_code: 必填。“推广产品”直播观众跳转小程序商城时会在小程序path中带上ww_share_code=xxxxx参数，
                    ww_share_code五分钟内有效。

        Returns:
            GetLivingShareInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_living_share_info",
            json=self._checked_body(GetLivingShareInfoBody, fields),
            result_processor=response_parser(GetLivingShareInfoResponse),
        )

    def get_user_all_living_id(
        self, **fields: Unpack[GetUserAllLivingIdBody]
    ) -> GetUserAllLivingIdResponse:
        """接口英文名：get_user_all_livingid.

        该接口用于获取老师直播ID列表。

        https://developer.work.weixin.qq.com/document/path/93739

        Args:
            **fields: GetUserAllLivingIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
                limit: 每次拉取的数据量，默认值和最大值都为100。

        Returns:
            GetUserAllLivingIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_user_all_livingid",
            json=self._checked_body(GetUserAllLivingIdBody, fields),
            result_processor=response_parser(GetUserAllLivingIdResponse),
        )

    def get_user_living_id(
        self, **fields: Unpack[GetUserLivingIdBody]
    ) -> GetUserLivingIdResponse:
        """接口英文名：get_user_livingid.

        该接口用于获取成员直播ID列表。

        https://developer.work.weixin.qq.com/document/path/92735

        Args:
            **fields: GetUserLivingIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                begin_time: 必填。开始时间，最长只能拉取180天前数据。只能取到2020-04-23日后数据。
                end_time: 必填。结束时间，时间跨度不超过180天。
                next_key: 上一次调用时返回的next_key，初次调用可以填"0"。
                limit: 每次拉取的数据量，默认值和最大值都为100。

        Returns:
            GetUserLivingIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_user_livingid",
            json=self._checked_body(GetUserLivingIdBody, fields),
            result_processor=response_parser(GetUserLivingIdResponse),
        )

    def get_watch_stat(
        self, **fields: Unpack[GetWatchStatBody]
    ) -> GetWatchStatResponse:
        """接口英文名：get_watch_stat.

        该接口用于获取直播观看明细。

        https://developer.work.weixin.qq.com/document/path/93636

        Args:
            **fields: GetWatchStatBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                living_id: 必填。直播的id，协议字段 livingid。
                next_key: 上一次调用时返回的next_key，初次调用可以填"0"。

        Returns:
            GetWatchStatResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/get_watch_stat",
            json=self._checked_body(GetWatchStatBody, fields),
            result_processor=response_parser(GetWatchStatResponse),
        )

    def modify(self, **fields: Unpack[ModifyBody]) -> StatusResponse:
        """接口英文名：modify.

        该接口用于修改预约直播。

        https://developer.work.weixin.qq.com/document/path/93640

        Args:
            **fields: ModifyBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                living_id: 必填。直播id，仅允许修改预约状态下的直播id，协议字段 livingid。
                theme: 直播的标题，最多支持60个字节。
                living_start: 直播开始时间的unix时间戳。
                living_duration: 直播持续时长。
                description: 直播的简介，最多支持300个字节。
                type: 直播的类型，0：通用直播，1：小班课，2：大班课，3：企业培训，4：活动直播。其中大班课和小班课仅k12学校和IT行业类型能够发起。
                remind_time: 指定直播开始前多久提醒用户，相对于living_start前的秒数，默认为0。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/living/modify",
            json=self._checked_body(ModifyBody, fields),
            result_processor=response_parser(StatusResponse),
        )
