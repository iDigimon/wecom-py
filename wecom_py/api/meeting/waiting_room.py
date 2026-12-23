"""企业微信 meeting.waiting_room 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.meeting.waiting_room import (
    GetCurrentUserListBody,
    GetCurrentUserListResponse,
    GetUserListBody,
    GetUserListResponse,
)
from .. import WorkAPI


class WaitingRoomAPI(WorkAPI):
    """企业微信 meeting.waiting_room 资源."""

    def get_current_user_list(
        self, **fields: Unpack[GetCurrentUserListBody]
    ) -> GetCurrentUserListResponse:
        """接口英文名：get_current_user_list.

        该接口用于获取实时等候室成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98163

        Args:
            **fields: GetCurrentUserListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                limit: 分页大小，默认10，最大50。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。

        Returns:
            GetCurrentUserListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/waitingroom/get_current_user_list",
            json=self._checked_body(GetCurrentUserListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCurrentUserListResponse),
        )

    def get_user_list(self, **fields: Unpack[GetUserListBody]) -> GetUserListResponse:
        """接口英文名：get_user_list.

        该接口用于获取等候室成员记录。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98164

        Args:
            **fields: GetUserListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                limit: 分页大小，默认20，最大50。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。

        Returns:
            GetUserListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/waitingroom/get_user_list",
            json=self._checked_body(GetUserListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetUserListResponse),
        )
