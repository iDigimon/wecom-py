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
            **fields: CancelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 living_id。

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
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 anchor_user_id、theme、living_start、living_duration。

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
            **fields: DeleteReplayDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 living_id。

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
            **fields: GetLivingCodeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 living_id、open_id。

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
            **fields: GetLivingShareInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 ww_share_code。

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
            **fields: GetUserAllLivingIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id。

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
            **fields: GetUserLivingIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、begin_time、end_time。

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
            **fields: GetWatchStatBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 living_id。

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
            **fields: ModifyBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 living_id。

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
