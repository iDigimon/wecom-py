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
            **fields: CreateThemeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                operator_user_id: 必填。操作者的openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会所用的设备id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_topic: 必填。投票主题，最多50个字符。
                poll_desc: 必填。投票主题描述，最多100个字符。
                poll_questions: 必填。投票问题数组，每个投票支持添加10个问题。
                    每项须含 question_type、question_desc、poll_option。
                is_anony: 投票是否匿名，0 实名（默认），1 匿名。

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

        poll_theme_id 和 poll_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/98839

        Args:
            **fields: DeleteBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                operator_user_id: 必填。操作者的openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会的设备id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_theme_id: 投票主题 ID，传入则代表删除投票主题，删除投票主题不影响投票实例。
                    投票主题 ID 和投票 ID 二选一，如果都传入，会使用投票 ID。
                poll_id: 投票 ID，传入则代表删除投票实例。当主题下所有主题实例被删，则投票主题也被删除。
                    投票主题 ID 和投票 ID 二选一，如果都传入，会使用投票 ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/poll/delete",
            json=self._checked_body(
                DeleteBody,
                fields,
                any_of=("poll_theme_id", "poll_id"),
            ),
            result_processor=response_parser(StatusResponse),
        )

    def finish(self, **fields: Unpack[FinishBody]) -> StatusResponse:
        """接口英文名：finish.

        该接口用于结束会议投票。

        https://developer.work.weixin.qq.com/document/path/98841

        Args:
            **fields: FinishBody 定义的关键字参数。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_theme_id: 必填。投票主题ID。
                poll_id: 必填。投票 ID。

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
            **fields: GetPollDetailBody 定义的关键字参数。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备对应的id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_id: 必填。投票ID。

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
            **fields: GetPollListBody 定义的关键字参数。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备对应的id。
                meeting_id: 必填。会议ID，协议字段 meetingid。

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
            **fields: GetThemeInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备对应的id。
                poll_theme_id: 必填。投票主题id。
                meeting_id: 会议ID，协议字段 meetingid。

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
            **fields: StartBody 定义的关键字参数。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会的设备id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_theme_id: 必填。投票主题 ID。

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
            **fields: UpdateThemeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                operator_user_id: 必填。操作者openid，协议字段 operator_userid。
                instance_id: 必填。操作者入会设备对应的id。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                poll_theme_id: 必填。投票主题id。
                poll_topic: 必填。投票主题，最多50个字符。
                poll_desc: 必填。投票主题描述，最多100个字符。
                poll_questions: 必填。投票问题数组，每个投票支持添加10个问题。
                    每项须含 question_type、question_desc、poll_option。
                is_anony: 投票是否匿名，0 实名（默认），1 匿名。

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
