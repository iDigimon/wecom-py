"""企业微信 todo 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.todo import GetBody, GetResponse, UpdateBody
from . import WorkAPI


class TodoAPI(WorkAPI):
    """企业微信 todo 资源."""

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取待办详情。

        https://developer.work.weixin.qq.com/document/path/101524

        Args:
            **fields: GetBody 定义的关键字参数。
                todo_id: 必填。待办ID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/todo/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新待办状态。

        https://developer.work.weixin.qq.com/document/path/101534

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                todo_id: 必填。待办ID。
                status: 待办整体状态。0 - 完成1 - 进行中。
                attendees: 待办参与人列表，最多支持20个参与人。可不传或传空数组；不传或为空时不修改参与人列表。每项须含 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/todo/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
