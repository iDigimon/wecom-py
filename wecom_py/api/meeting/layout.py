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
            **fields: AddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                layout_list: 必填。布局对象列表。每项可传 layout_name、page_list。
                default_layout_order: 布局列表中会议需要应用的布局序号，从1开始计数（首次添加时若该参数不送，
                    则默认选中第一个布局作为会议应用的布局）。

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
            **fields: AddBackgroundBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                image_list: 必填。图片对象列表。每项可传 image_md5、image_url。
                default_image_order: 图片列表中会议需要使用的背景图片序号，从1开始计数。不填默认为1。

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
            **fields: BatchDeleteBackgroundBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                background_id_list: 必填。背景 ID 列表。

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
            **fields: DeleteBackgroundBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                background_id: 必填。背景 ID。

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
            **fields: ListBackgroundBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。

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
            allow_retry=True,
            result_processor=response_parser(ListTemplateResponse),
        )

    def set_default(self, **fields: Unpack[SetDefaultBody]) -> StatusResponse:
        """接口英文名：set_default.

        该接口用于设置会议默认布局。

        https://developer.work.weixin.qq.com/document/path/98847

        Args:
            **fields: SetDefaultBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                selected_layout_id: 必填。会议应用的布局 ID（若送空""，表示恢复成会议自带的默认原始布局）。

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
            **fields: SetDefaultBackgroundBody 定义的关键字参数。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                selected_background_id: 必填。会议应用的背景 ID（若送空""，则表示恢复成会议默认的黑色背景）。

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
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                layout_id: 必填。布局 ID。
                page_list: 必填。布局对象列表。
                    每项可传 layout_template_id、user_seat_list、enable_polling 等。
                enable_set_default: 是否设置为会议应用的布局，默认不设置。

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
