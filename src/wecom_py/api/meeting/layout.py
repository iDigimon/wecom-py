"""企业微信 meeting.layout 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.meeting.layout import (
    AddBackgroundBody,
    AddBackgroundResponse,
    AddBody,
    AddResponse,
    BatchDeleteBackgroundBody,
    DeleteBackgroundBody,
    ListBackgroundBody,
    ListBackgroundResponse,
    ListTemplateResponse,
    SetDefaultBackgroundBody,
    SetDefaultBody,
    UpdateBody,
)
from .. import WorkAPI


class LayoutAPI(WorkAPI):
    """企业微信 meeting.layout 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加会议基础布局。

        https://developer.work.weixin.qq.com/document/path/98845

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
            "/cgi-bin/meeting/layout/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    def add_background(
        self, **fields: Unpack[AddBackgroundBody]
    ) -> AddBackgroundResponse:
        """接口英文名：add_background.

        该接口用于添加会议背景。

        https://developer.work.weixin.qq.com/document/path/98851

        Args:
            **fields: AddBackgroundBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、image_list。

        Returns:
            AddBackgroundResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/layout/add_background",
            json=self._checked_body(AddBackgroundBody, fields),
            result_processor=response_parser(AddBackgroundResponse),
        )

    def batch_delete_background(
        self, **fields: Unpack[BatchDeleteBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：batch_delete_background.

        该接口用于批量删除会议背景。

        https://developer.work.weixin.qq.com/document/path/98854

        Args:
            **fields: BatchDeleteBackgroundBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、background_id_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/layout/batch_delete_background",
            json=self._checked_body(BatchDeleteBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_background(
        self, **fields: Unpack[DeleteBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：delete_background.

        该接口用于删除会议背景。

        https://developer.work.weixin.qq.com/document/path/98853

        Args:
            **fields: DeleteBackgroundBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、background_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/layout/delete_background",
            json=self._checked_body(DeleteBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def list_background(
        self, **fields: Unpack[ListBackgroundBody]
    ) -> ListBackgroundResponse:
        """接口英文名：list_background.

        该接口用于获取会议背景列表。

        https://developer.work.weixin.qq.com/document/path/98856

        Args:
            **fields: ListBackgroundBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            ListBackgroundResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/layout/list_background",
            json=self._checked_body(ListBackgroundBody, fields),
            result_processor=response_parser(ListBackgroundResponse),
        )

    def list_template(self) -> ListTemplateResponse:
        """接口英文名：list_template.

        该接口用于获取布局模板列表。

        https://developer.work.weixin.qq.com/document/path/98844

        Returns:
            ListTemplateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/meeting/layout/list_template",
            result_processor=response_parser(ListTemplateResponse),
        )

    def set_default(self, **fields: Unpack[SetDefaultBody]) -> StatusResponse:
        """接口英文名：set_default.

        该接口用于设置会议默认布局。

        https://developer.work.weixin.qq.com/document/path/98847

        Args:
            **fields: SetDefaultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、selected_layout_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/layout/set_default",
            json=self._checked_body(SetDefaultBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_default_background(
        self, **fields: Unpack[SetDefaultBackgroundBody]
    ) -> StatusResponse:
        """接口英文名：set_default_background.

        该接口用于设置会议默认背景。

        https://developer.work.weixin.qq.com/document/path/98852

        Args:
            **fields: SetDefaultBackgroundBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、selected_background_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/layout/set_default_background",
            json=self._checked_body(SetDefaultBackgroundBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改会议基础布局。

        https://developer.work.weixin.qq.com/document/path/98846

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
            "/cgi-bin/meeting/layout/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
