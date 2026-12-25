"""企业微信 oa.schedule 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.oa.schedule import (
    AddAttendeesBody,
    AddBody,
    AddResponse,
    DelAttendeesBody,
    DelBody,
    GetBody,
    GetByCalendarBody,
    GetByCalendarResponse,
    GetResponse,
    UpdateBody,
    UpdateResponse,
    _check_times,
    _check_update,
)
from .. import WorkAPI


class ScheduleAPI(WorkAPI):
    """企业微信 oa.schedule 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于创建日程。第三方应用须提供 schedule.cal_id。

        https://developer.work.weixin.qq.com/document/path/93648
        https://developer.work.weixin.qq.com/document/path/93703
        https://developer.work.weixin.qq.com/document/path/92622

        Args:
            **fields: AddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule: 必填。日程信息，结束时间不得早于开始时间。须含 start_time、end_time。
                agent_id: 企业应用标识，协议字段 agentid。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        body = self._checked_body(AddBody, fields, check=_check_times)
        if self.client.role == "third-party" and "cal_id" not in fields["schedule"]:
            raise ValueError("Third-party applications require schedule.cal_id")
        return self._request(
            "POST",
            "/cgi-bin/oa/schedule/add",
            json=body,
            result_processor=response_parser(AddResponse),
        )

    def add_attendees(self, **fields: Unpack[AddAttendeesBody]) -> StatusResponse:
        """接口英文名：add_attendees.

        该接口用于新增日程参与者。

        https://developer.work.weixin.qq.com/document/path/97721

        Args:
            **fields: AddAttendeesBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule_id: 必填。日程ID。创建日程时返回的ID。
                attendees: 日程参与者列表。累计最多支持1000人。每项须含 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/schedule/add_attendees",
            json=self._checked_body(AddAttendeesBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于取消日程。

        https://developer.work.weixin.qq.com/document/path/92625

        Args:
            **fields: DelBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule_id: 必填。日程ID。
                op_mode: 周期日程的操作范围。
                op_start_time: 本次操作开始生效的日程时间。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/schedule/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def del_attendees(self, **fields: Unpack[DelAttendeesBody]) -> StatusResponse:
        """接口英文名：del_attendees.

        该接口用于删除日程参与者。

        https://developer.work.weixin.qq.com/document/path/97722

        Args:
            **fields: DelAttendeesBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule_id: 必填。日程ID。创建日程时返回的ID。
                attendees: 日程参与者列表，最多可添加1000人。每项须含 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/schedule/del_attendees",
            json=self._checked_body(DelAttendeesBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取日程。

        https://developer.work.weixin.qq.com/document/path/92624

        Args:
            **fields: GetBody 定义的关键字参数。
                schedule_id_list: 必填。日程ID列表。一次最多拉取1000条。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/schedule/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    def get_by_calendar(
        self, **fields: Unpack[GetByCalendarBody]
    ) -> GetByCalendarResponse:
        """接口英文名：get_by_calendar.

        该接口用于获取日历下的日程列表。

        https://developer.work.weixin.qq.com/document/path/92626

        Args:
            **fields: GetByCalendarBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cal_id: 必填。日历ID。
                offset: 分页，偏移量, 默认为0。
                limit: 分页，预期请求的数据量，默认为500，取值范围 1 ~ 1000。

        Returns:
            GetByCalendarResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/schedule/get_by_calendar",
            json=self._checked_body(GetByCalendarBody, fields),
            result_processor=response_parser(GetByCalendarResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于覆盖更新已有日程。仅修改本次或修改本次及以后时须指定原周期开始时间。

        https://developer.work.weixin.qq.com/document/path/97720
        https://developer.work.weixin.qq.com/document/path/96204
        https://developer.work.weixin.qq.com/document/path/92623

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                schedule: 必填。日程信息，结束时间不得早于开始时间。须含 start_time、end_time、schedule_id。
                op_mode: 重复日程的修改范围，0 修改全部，1 只修改本次，2 修改本次及以后。
                op_start_time: 模式 1、2 必填，目标周期原来的开始时间戳，单位为秒。
                skip_attendees: 1 保留现有参与人，0 更新参与人。

        Returns:
            UpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/schedule/update",
            json=self._checked_body(UpdateBody, fields, check=_check_update),
            result_processor=response_parser(UpdateResponse),
        )
