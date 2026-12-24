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

        查询跨度不能超过30天。

        https://developer.work.weixin.qq.com/document/path/99651

        Args:
            **fields: GetStartListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                type: 必填。查询会议记录，1 表示成功发起，2 表示因企业并发会议数达到上限而发起失败。
                begin_time: 必填。查询范围起始时间戳，单位为秒。
                end_time: 必填。查询范围结束时间戳，单位为秒。
                limit: 每次拉取的数据量，默认值200，最大值1000。
                cursor: 用于分页查询的游标，由上一次调用返回，首次调用可不填。

        Returns:
            GetStartListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/statistics/get_start_list",
            json=self._checked_body(
                GetStartListBody,
                fields,
                max_days=30,
            ),
            result_processor=response_parser(GetStartListResponse),
        )
