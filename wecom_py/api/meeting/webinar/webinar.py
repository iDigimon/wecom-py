"""企业微信 meeting.webinar.webinar 接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ....models.meeting.webinar.webinar import (
    CancelBody,
    CreateBody,
    CreateResponse,
    GetBody,
    GetResponse,
    ListGuestBody,
    ListGuestResponse,
    UpdateBody,
    UpdateGuestListBody,
    UpdateWarmUpBody,
    _check_webinar,
)
from ... import WorkAPI


class WebinarAPI(WorkAPI):
    """企业微信 meeting.webinar.webinar 资源."""

    def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel.

        该接口用于取消网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98870

        Args:
            **fields: CancelBody 定义的关键字参数。
                meeting_id: 必填。网络研讨会ID，协议字段 meetingid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/cancel",
            json=self._checked_body(CancelBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        admission_type 为 2 时须提供 4 至 6 位数字密码，允许回放时须启用云录制。

        https://developer.work.weixin.qq.com/document/path/98842

        Args:
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                admin_user_id: 必填。网络研讨会管理员userid，协议字段 admin_userid。
                title: 必填。网络研讨会主题（1~255位字符长度）。
                start_time: 必填。会议开始时间戳（单位秒），不能少于当前时间戳半小时以上。
                end_time: 必填。会议结束时间戳（单位秒）。
                admission_type: 必填。观众观看条件，0 公开，1 须报名，2 须输入密码。
                playback_for_audience: 必填。是否允许观众观看回放，必填。
                    开启时须将 auto_record_type 设为 "cloud"。
                sponsor: 主办方名称（1~40位字符长度）。
                hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。 注意：修改时传入，则会覆盖原有设置。每项须含 userid。
                password: 观众观看密码（4~6位数字），当 admission_type = 2 时必传，
                    且仅当 admission_type = 2 时才生效。
                cover_url: 网络研讨会封面地址。
                description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。该参数需要开启活动页配置（activity_page）。
                enable_guest_invite_link: 是否允许通过邀请链接自动成为嘉宾，默认 False。
                media_setting: 媒体参数配置。
                    可传 enable_enter_mute、allow_unmute_self、allow_enter_before_host 等。
                enable_qa: 是否开启问答，默认 True。
                sensitive_words: 聊天敏感词，包含敏感词的观众公共聊天将不会出现在您的会议中，最多可添加50个敏感词，
                    单个敏感词限制10个中文字符长度。
                enable_manual_check: 是否开启人工审核，默认 False。
                activity_page: 是否开启活动页，默认 True。
                display_number_of_attendees: 启用 activity_page 后，传 1 显示已报名或已预约人数（默认），
                    传 0 隐藏。
                preparation_mode: 是否开启准备模式。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/create",
            json=self._checked_body(
                CreateBody,
                fields,
                check=_check_webinar,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CreateResponse),
        )

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取网络研讨会详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        meeting_id 和 meeting_code 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/98860

        Args:
            **fields: GetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 研讨会 ID，和会议号至少提供一项，同时传入时优先使用此 ID，协议字段 meetingid。
                meeting_code: 研讨会会议号。未传 meeting_id 时必填。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/get",
            json=self._checked_body(
                GetBody, fields, any_of=("meeting_id", "meeting_code")
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetResponse),
        )

    def list_guest(self, **fields: Unpack[ListGuestBody]) -> ListGuestResponse:
        """接口英文名：list_guest.

        该接口用于获取网络研讨会嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        meeting_id 和 meeting_code 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/98871

        Args:
            **fields: ListGuestBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 研讨会 ID，和会议号至少提供一项，同时传入时优先使用此 ID，协议字段 meetingid。
                meeting_code: 研讨会会议号。未传 meeting_id 时必填。

        Returns:
            ListGuestResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/list_guest",
            json=self._checked_body(
                ListGuestBody, fields, any_of=("meeting_id", "meeting_code")
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListGuestResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改网络研讨会。

        仅已配置在会议可调用列表中的自建应用可调用。

        admission_type 为 2 时须提供 4 至 6 位数字密码，允许回放时须启用云录制。

        https://developer.work.weixin.qq.com/document/path/98843

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。网络研讨会ID，协议字段 meetingid。
                title: 必填。网络研讨会主题（1~255位字符长度）。
                start_time: 必填。会议开始时间戳（单位秒），不能少于当前时间戳半小时以上。
                end_time: 必填。会议结束时间戳（单位秒）。
                admission_type: 必填。观众观看条件，0 公开，1 须报名，2 须输入密码。
                playback_for_audience: 必填。是否允许观众观看回放，必填。
                    开启时须将 auto_record_type 设为 "cloud"。
                sponsor: 主办方名称（1~40位字符长度）。
                hosts: 主持人的成员 ID，默认为网络研讨会管理员admin_userid。 注意：修改时传入，则会覆盖原有设置。每项须含 userid。
                password: 观众观看密码（4~6位数字），当 admission_type = 2 时必传，
                    且仅当 admission_type = 2 时才生效。
                cover_url: 网络研讨会封面地址。
                description: 网络研讨会描述详情，仅支持纯文本，1~5000位字符长度。该参数需要开启活动页配置（activity_page）。
                enable_guest_invite_link: 是否允许通过邀请链接自动成为嘉宾，默认 False。
                media_setting: 媒体参数配置列表。
                    每项可传 enable_enter_mute、allow_unmute_self、allow_enter_before_host 等。
                enable_qa: 是否开启问答，默认 True。
                sensitive_words: 聊天敏感词，包含敏感词的观众公共聊天将不会出现在您的会议中，最多可添加50个敏感词，
                    单个敏感词限制10个中文字符长度。
                enable_manual_check: 是否开启人工审核，默认 False。
                activity_page: 是否开启活动页，默认 True。
                display_number_of_attendees: 启用 activity_page 后，传 1 显示已报名或已预约人数（默认），
                    传 0 隐藏。
                preparation_mode: 是否开启准备模式。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/update",
            json=self._checked_body(
                UpdateBody,
                fields,
                check=_check_webinar,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def update_guest_list(
        self, **fields: Unpack[UpdateGuestListBody]
    ) -> StatusResponse:
        """接口英文名：update_guest_list.

        该接口用于更新网络研讨会嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98872

        Args:
            **fields: UpdateGuestListBody 定义的关键字参数。
                meeting_id: 必填。网络研讨会ID，协议字段 meetingid。
                guests: 必填。网络研讨会嘉宾列表。每项须含 guest_type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/update_guest_list",
            json=self._checked_body(UpdateGuestListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def update_warm_up(self, **fields: Unpack[UpdateWarmUpBody]) -> StatusResponse:
        """接口英文名：update_warm_up.

        该接口用于管理网络研讨会暖场配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98882

        Args:
            **fields: UpdateWarmUpBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。网络研讨会ID，协议字段 meetingid。
                warm_up_picture: 会前预热图片。
                warm_up_video: 会前预热视频。
                allow_attendees_invite_others: 是否允许参会者在暖场中邀请其他人，默认 True。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/update_warm_up",
            json=self._checked_body(UpdateWarmUpBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
