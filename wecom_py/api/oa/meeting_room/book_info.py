"""企业微信 oa.meeting_room.book_info 接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ....models.oa.meeting_room.book_info import GetBody, GetResponse
from ... import WorkAPI


class BookInfoAPI(WorkAPI):
    """企业微信 oa.meeting_room.book_info 资源."""

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于根据会议室预定ID查询预定详情。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: GetBody 定义的关键字参数。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                booking_id: 必填。会议室的预定id。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/bookinfo/get",
            json=self._checked_body(GetBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetResponse),
        )
