"""企业微信 pstn_cc 接口."""

from typing_extensions import Unpack

from ..core.responses import response_parser
from ..models.pstn_cc import (
    CallBody,
    CallResponse,
    GetStatesBody,
    GetStatesResponse,
)
from . import WorkAPI


class PstnCcAPI(WorkAPI):
    """企业微信 pstn_cc 资源."""

    def call(self, **fields: Unpack[CallBody]) -> CallResponse:
        """接口英文名：call.

        该接口用于发起语音电话。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/91627

        Args:
            **fields: CallBody 定义的关键字参数。
                callee_user_id: 必填。需要呼叫的列表，协议字段 callee_userid。

        Returns:
            CallResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/pstncc/call",
            json=self._checked_body(CallBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallResponse),
        )

    def get_states(self, **fields: Unpack[GetStatesBody]) -> GetStatesResponse:
        """接口英文名：getstates.

        该接口用于获取接听状态。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/91628

        Args:
            **fields: GetStatesBody 定义的关键字参数。
                callee_user_id: 必填。用户id，协议字段 callee_userid。
                call_id: 必填。发起自动语音来电callid，协议字段 callid。

        Returns:
            GetStatesResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/pstncc/getstates",
            json=self._checked_body(GetStatesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetStatesResponse),
        )
