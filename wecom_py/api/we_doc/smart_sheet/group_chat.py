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
            **fields: GetBody 定义的关键字参数。
                doc_id: 必填。智能表格ID。需为当前应用创建的智能表格，协议字段 docid。
                chat_id: 必填。群聊ID，需为智能表自动规则创建群聊ID。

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
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能表格ID。需为当前应用创建的智能表格，协议字段 docid。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 每页记录数。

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
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能表格ID。需为当前应用创建的智能表格，协议字段 docid。
                chat_id: 必填。群聊ID，需为对应智能表自动规则创建群聊的ID。
                owner: 新群主的id。若不需更新，请忽略此参数。del_user_list包含群主时本字段必填。
                add_user_list: 添加成员的id列表，一次最多传入500人。
                del_user_list: 踢出成员的id列表，一次最多传入500人。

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
