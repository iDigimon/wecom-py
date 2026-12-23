"""企业微信 meeting.poll 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.meeting.poll import (
    CreateThemeBody,
    CreateThemeResponse,
    DeleteBody,
    FinishBody,
    GetPollDetailBody,
    GetPollDetailResponse,
    GetPollListBody,
    GetPollListResponse,
    GetThemeInfoBody,
    GetThemeInfoResponse,
    StartBody,
    StartResponse,
    UpdateThemeBody,
)
from .. import WorkAPI


class PollAPI(WorkAPI):
    """企业微信 meeting.poll 资源."""

    def create_theme(self, **fields: Unpack[CreateThemeBody]) -> CreateThemeResponse:
        """接口英文名：create_theme.

        该接口用于创建会议投票主题。

        https://developer.work.weixin.qq.com/document/path/98834

        Args:
            **fields: CreateThemeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 operator_user_id、instance_id、meeting_id、poll_topic、poll_desc、poll_questions。

        Returns:
            CreateThemeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/create_theme",
            json=self._checked_body(CreateThemeBody, fields),
            result_processor=response_parser(CreateThemeResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除会议投票。

        https://developer.work.weixin.qq.com/document/path/98839

        Args:
            **fields: DeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 operator_user_id、instance_id、meeting_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def finish(self, **fields: Unpack[FinishBody]) -> StatusResponse:
        """接口英文名：finish.

        该接口用于结束会议投票。

        https://developer.work.weixin.qq.com/document/path/98841

        Args:
            **fields: FinishBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 operator_user_id、instance_id、meeting_id、poll_theme_id、poll_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/finish",
            json=self._checked_body(FinishBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_poll_detail(
        self, **fields: Unpack[GetPollDetailBody]
    ) -> GetPollDetailResponse:
        """接口英文名：get_poll_detail.

        该接口用于获取会议投票详情。

        https://developer.work.weixin.qq.com/document/path/98838

        Args:
            **fields: GetPollDetailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 operator_user_id、instance_id、meeting_id、poll_id。

        Returns:
            GetPollDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/get_poll_detail",
            json=self._checked_body(GetPollDetailBody, fields),
            result_processor=response_parser(GetPollDetailResponse),
        )

    def get_poll_list(self, **fields: Unpack[GetPollListBody]) -> GetPollListResponse:
        """接口英文名：get_poll_list.

        该接口用于获取会议投票列表。

        https://developer.work.weixin.qq.com/document/path/98836

        Args:
            **fields: GetPollListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 operator_user_id、instance_id、meeting_id。

        Returns:
            GetPollListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/get_poll_list",
            json=self._checked_body(GetPollListBody, fields),
            result_processor=response_parser(GetPollListResponse),
        )

    def get_theme_info(
        self, **fields: Unpack[GetThemeInfoBody]
    ) -> GetThemeInfoResponse:
        """接口英文名：get_theme_info.

        该接口用于获取会议投票主题信息。

        https://developer.work.weixin.qq.com/document/path/98837

        Args:
            **fields: GetThemeInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 operator_user_id、instance_id、poll_theme_id。

        Returns:
            GetThemeInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/get_theme_info",
            json=self._checked_body(GetThemeInfoBody, fields),
            result_processor=response_parser(GetThemeInfoResponse),
        )

    def start(self, **fields: Unpack[StartBody]) -> StartResponse:
        """接口英文名：start.

        该接口用于发起会议投票。

        https://developer.work.weixin.qq.com/document/path/98840

        Args:
            **fields: StartBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 operator_user_id、instance_id、meeting_id、poll_theme_id。

        Returns:
            StartResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/start",
            json=self._checked_body(StartBody, fields),
            result_processor=response_parser(StartResponse),
        )

    def update_theme(self, **fields: Unpack[UpdateThemeBody]) -> StatusResponse:
        """接口英文名：update_theme.

        该接口用于修改会议投票主题。

        https://developer.work.weixin.qq.com/document/path/98835

        Args:
            **fields: UpdateThemeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 operator_user_id、instance_id、meeting_id、poll_theme_id、poll_topic、poll_desc、poll_questions。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/update_theme",
            json=self._checked_body(UpdateThemeBody, fields),
            result_processor=response_parser(StatusResponse),
        )
