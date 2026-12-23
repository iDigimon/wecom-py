"""企业微信 we_doc.smart_sheet.group_chat 接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ....models.we_doc.smart_sheet.group_chat import (
    GetBody,
    GetResponse,
    ListBody,
    ListResponse,
    UpdateBody,
)
from ... import WorkAPI


class GroupChatAPI(WorkAPI):
    """企业微信 we_doc.smart_sheet.group_chat 资源."""

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取群聊会话。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/101028

        Args:
            **fields: GetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、chat_id。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/get",
            json=self._checked_body(GetBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取群聊列表。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/100989

        Args:
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/list",
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改群聊会话。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/101029

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、chat_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/groupchat/update",
            json=self._checked_body(UpdateBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
