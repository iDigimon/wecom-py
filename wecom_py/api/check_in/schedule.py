"""打卡排班接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.check_in.schedule import (
    GetCheckInScheduleListBody,
    GetCheckInScheduleListResponse,
    SetCheckInScheduleListBody,
)
from .. import WorkAPI


class ScheduleAPI(WorkAPI):
    """管理打卡排班."""

    def get_check_in_schedule_list(
        self, **fields: Unpack[GetCheckInScheduleListBody]
    ) -> GetCheckInScheduleListResponse:
        """接口英文名：getcheckinschedulist.

        该接口用于获取打卡人员排班信息。

        查询跨度不能超过一个月（按 31 天上限校验）。

        https://developer.work.weixin.qq.com/document/path/93380

        Args:
            **fields: GetCheckInScheduleListBody 定义的关键字参数。
                start_time: 必填。获取排班信息的开始时间。Unix时间戳，协议字段 starttime。
                end_time: 必填。获取排班信息的结束时间。Unix时间戳（与starttime跨度不超过一个月），协议字段 endtime。
                user_id_list: 必填。需要获取排班信息的用户列表（不超过100个），协议字段 useridlist。

        Returns:
            GetCheckInScheduleListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckinschedulist",
            json=self._checked_body(
                GetCheckInScheduleListBody,
                fields,
                max_days=31,
            ),
            result_processor=response_parser(GetCheckInScheduleListResponse),
        )

    def set_check_in_schedule_list(
        self, **fields: Unpack[SetCheckInScheduleListBody]
    ) -> StatusResponse:
        """接口英文名：setcheckinschedulist.

        该接口用于为打卡人员排班。

        https://developer.work.weixin.qq.com/document/path/93385

        Args:
            **fields: SetCheckInScheduleListBody 定义的关键字参数。
                group_id: 必填。打卡规则的规则id，可通过“获取打卡规则”、“获取打卡数据”、“获取打卡人员排班信息”等相关接口获取，
                    协议字段 groupid。
                items: 必填。排班表信息。每项须含 userid、day、schedule_id。
                year_month: 必填。排班表月份，格式为年月，如202011，协议字段 yearmonth。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/setcheckinschedulist",
            json=self._checked_body(SetCheckInScheduleListBody, fields),
            result_processor=response_parser(StatusResponse),
        )
