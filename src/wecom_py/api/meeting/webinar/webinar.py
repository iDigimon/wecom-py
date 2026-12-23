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
            **fields: CancelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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

        https://developer.work.weixin.qq.com/document/path/98842

        Args:
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 admin_user_id、title、start_time、end_time、admission_type。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/create",
            json=self._checked_body(CreateBody, fields),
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
            **fields: GetBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: ListGuestBody 中的业务字段，嵌套对象使用协议字段名。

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

        https://developer.work.weixin.qq.com/document/path/98843

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、title、start_time、end_time、admission_type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/webinar/update",
            json=self._checked_body(UpdateBody, fields),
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
            **fields: UpdateGuestListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、guests。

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
            **fields: UpdateWarmUpBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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
