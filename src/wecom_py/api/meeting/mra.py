"""企业微信 meeting.mra 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.meeting.mra import (
    HangUpBody,
    QueryStatusBody,
    QueryStatusResponse,
    SetDefaultLayoutBody,
    SetRaiseHandBody,
)
from .. import WorkAPI


class MraAPI(WorkAPI):
    """企业微信 meeting.mra 资源."""

    def hang_up(self, **fields: Unpack[HangUpBody]) -> StatusResponse:
        """接口英文名：hangup.

        该接口用于挂断 MRA 呼叫。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98789

        Args:
            **fields: HangUpBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/mra/hangup",
            json=self._checked_body(HangUpBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def query_status(self, **fields: Unpack[QueryStatusBody]) -> QueryStatusResponse:
        """接口英文名：query_status.

        该接口用于获取 MRA 状态信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98786

        Args:
            **fields: QueryStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、tmp_open_id。

        Returns:
            QueryStatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/mra/query_status",
            json=self._checked_body(QueryStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(QueryStatusResponse),
        )

    def set_default_layout(
        self, **fields: Unpack[SetDefaultLayoutBody]
    ) -> StatusResponse:
        """接口英文名：set_default_layout.

        该接口用于切换 MRA 默认布局。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98787

        Args:
            **fields: SetDefaultLayoutBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、default_layout、default_no_video_user。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/mra/set_default_layout",
            json=self._checked_body(SetDefaultLayoutBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def set_raise_hand(self, **fields: Unpack[SetRaiseHandBody]) -> StatusResponse:
        """接口英文名：set_raise_hand.

        该接口用于设置 MRA 举手或手放下。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98788

        Args:
            **fields: SetRaiseHandBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、raise_hand。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/mra/set_raise_hand",
            json=self._checked_body(SetRaiseHandBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
