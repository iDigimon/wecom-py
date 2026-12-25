"""企业微信 school.living 接口."""

from typing_extensions import Unpack

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import LivingIdParams
from ...models.school.living import (
    GetLivingInfoResponse,
    GetUnwatchStatBody,
    GetUnwatchStatResponse,
    GetUnwatchStatV2Body,
    GetUnwatchStatV2Response,
    GetWatchStatBody,
    GetWatchStatResponse,
    GetWatchStatV2Body,
    GetWatchStatV2Response,
)
from .. import WorkAPI


class LivingAPI(WorkAPI):
    """企业微信 school.living 资源."""

    @renamed_keywords(livingid="living_id")
    def get_living_info(self, *, living_id: str) -> GetLivingInfoResponse:
        """接口英文名：get_living_info.

        该接口用于获取直播详情。

        https://developer.work.weixin.qq.com/document/path/93740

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
            "/cgi-bin/school/living/get_living_info",
            allow_retry=True,
            params=LivingIdParams(living_id=living_id).to_payload(),
            result_processor=response_parser(GetLivingInfoResponse),
        )

    def get_unwatch_stat(
        self, **fields: Unpack[GetUnwatchStatBody]
    ) -> GetUnwatchStatResponse:
        """接口英文名：get_unwatch_stat.

        该接口用于获取未观看直播统计。

        https://developer.work.weixin.qq.com/document/path/93742

        Args:
            **fields: GetUnwatchStatBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                living_id: 必填。直播id，协议字段 livingid。
                next_key: 上一次调用时返回的next_key，初次调用可以填"0"。

        Returns:
            GetUnwatchStatResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/living/get_unwatch_stat",
            json=self._checked_body(GetUnwatchStatBody, fields),
            result_processor=response_parser(GetUnwatchStatResponse),
        )

    def get_unwatch_stat_v2(
        self, **fields: Unpack[GetUnwatchStatV2Body]
    ) -> GetUnwatchStatV2Response:
        """接口英文名：get_unwatch_stat_v2.

        该接口用于获取未观看直播统计V2。

        https://developer.work.weixin.qq.com/document/path/95795

        Args:
            **fields: GetUnwatchStatV2Body 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                living_id: 必填。直播id，协议字段 livingid。
                next_cursor: 上一次调用时返回的next_cursor，初次调用可以填"0"。

        Returns:
            GetUnwatchStatV2Response 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/living/get_unwatch_stat_v2",
            json=self._checked_body(GetUnwatchStatV2Body, fields),
            result_processor=response_parser(GetUnwatchStatV2Response),
        )

    def get_watch_stat(
        self, **fields: Unpack[GetWatchStatBody]
    ) -> GetWatchStatResponse:
        """接口英文名：get_watch_stat.

        该接口用于获取观看直播统计。

        https://developer.work.weixin.qq.com/document/path/93741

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
            "/cgi-bin/school/living/get_watch_stat",
            json=self._checked_body(GetWatchStatBody, fields),
            result_processor=response_parser(GetWatchStatResponse),
        )

    def get_watch_stat_v2(
        self, **fields: Unpack[GetWatchStatV2Body]
    ) -> GetWatchStatV2Response:
        """接口英文名：get_watch_stat_v2.

        该接口用于获取观看直播统计V2。

        https://developer.work.weixin.qq.com/document/path/95793

        Args:
            **fields: GetWatchStatV2Body 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                living_id: 必填。直播的id，协议字段 livingid。
                next_cursor: 上一次调用时返回的next_cursor，初次调用可以填"0"。

        Returns:
            GetWatchStatV2Response 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/living/get_watch_stat_v2",
            json=self._checked_body(GetWatchStatV2Body, fields),
            result_processor=response_parser(GetWatchStatV2Response),
        )
