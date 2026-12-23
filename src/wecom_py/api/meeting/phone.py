"""企业微信 meeting.phone 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.meeting.phone import (
    CallOutBody,
    CallOutResponse,
    GetCallOutStatusBody,
    GetCallOutStatusResponse,
    GetTmpOpenIdBody,
    GetTmpOpenIdResponse,
)
from .. import WorkAPI


class PhoneAPI(WorkAPI):
    """企业微信 meeting.phone 资源."""

    def call_out(self, **fields: Unpack[CallOutBody]) -> CallOutResponse:
        """接口英文名：callout.

        该接口用于批量外呼。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98823

        Args:
            **fields: CallOutBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、phone_numbers。

        Returns:
            CallOutResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/phone/callout",
            json=self._checked_body(CallOutBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallOutResponse),
        )

    def get_call_out_status(
        self, **fields: Unpack[GetCallOutStatusBody]
    ) -> GetCallOutStatusResponse:
        """接口英文名：get_callout_status.

        该接口用于获取会议的外呼状态。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98824

        Args:
            **fields: GetCallOutStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            GetCallOutStatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/phone/get_callout_status",
            json=self._checked_body(GetCallOutStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCallOutStatusResponse),
        )

    def get_tmp_open_id(
        self, **fields: Unpack[GetTmpOpenIdBody]
    ) -> GetTmpOpenIdResponse:
        """接口英文名：get_tmp_openid.

        该接口用于获取电话入会的成员ID。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98825

        Args:
            **fields: GetTmpOpenIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、phone_numbers。

        Returns:
            GetTmpOpenIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/phone/get_tmp_openid",
            json=self._checked_body(GetTmpOpenIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetTmpOpenIdResponse),
        )
