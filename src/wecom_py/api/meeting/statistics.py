"""企业微信 meeting.statistics 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.meeting.statistics import (
    GetStartListBody,
    GetStartListResponse,
)
from .. import WorkAPI


class StatisticsAPI(WorkAPI):
    """企业微信 meeting.statistics 资源."""

    def get_start_list(
        self, **fields: Unpack[GetStartListBody]
    ) -> GetStartListResponse:
        """接口英文名：get_start_list.

        该接口用于获取会议发起记录。

        https://developer.work.weixin.qq.com/document/path/99651

        Args:
            **fields: GetStartListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 type、begin_time、end_time。

        Returns:
            GetStartListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/statistics/get_start_list",
            json=self._checked_body(GetStartListBody, fields),
            result_processor=response_parser(GetStartListResponse),
        )
