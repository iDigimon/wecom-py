"""企业微信 meeting.advanced_layout 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.meeting.advanced_layout import (
    AddBody,
    AddResponse,
    ApplyBody,
    BatchDeleteBody,
    GetUserLayoutBody,
    GetUserLayoutResponse,
    ListBody,
    ListResponse,
    UpdateBody,
)
from .. import WorkAPI


class AdvancedLayoutAPI(WorkAPI):
    """企业微信 meeting.advanced_layout 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加会议高级布局。

        https://developer.work.weixin.qq.com/document/path/98861

        Args:
            **fields: AddBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、layout_list。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/advanced_layout/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    def apply(self, **fields: Unpack[ApplyBody]) -> StatusResponse:
        """接口英文名：apply.

        该接口用于设置高级布局。

        https://developer.work.weixin.qq.com/document/path/98869

        Args:
            **fields: ApplyBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、layout_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/advanced_layout/apply",
            json=self._checked_body(ApplyBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def batch_delete(self, **fields: Unpack[BatchDeleteBody]) -> StatusResponse:
        """接口英文名：batch_delete.

        该接口用于批量删除布局。

        https://developer.work.weixin.qq.com/document/path/98866

        Args:
            **fields: BatchDeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、layout_id_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/advanced_layout/batch_delete",
            json=self._checked_body(BatchDeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_user_layout(
        self, **fields: Unpack[GetUserLayoutBody]
    ) -> GetUserLayoutResponse:
        """接口英文名：get_user_layout.

        该接口用于获取用户布局。

        https://developer.work.weixin.qq.com/document/path/98865

        Args:
            **fields: GetUserLayoutBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、tmp_open_id、instance_id。

        Returns:
            GetUserLayoutResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/advanced_layout/get_user_layout",
            json=self._checked_body(GetUserLayoutBody, fields),
            result_processor=response_parser(GetUserLayoutResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取会议布局列表。

        https://developer.work.weixin.qq.com/document/path/98862

        Args:
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/advanced_layout/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改会议高级布局。

        https://developer.work.weixin.qq.com/document/path/98868

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、layout_id、page_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/advanced_layout/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
