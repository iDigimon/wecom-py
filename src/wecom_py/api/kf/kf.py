"""企业微信 kf.kf 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.kf.kf import (
    AddContactWayBody,
    AddContactWayResponse,
    GetCorpStatisticBody,
    GetCorpStatisticResponse,
    GetServicerStatisticBody,
    GetServicerStatisticResponse,
    GetStatisticBody,
    GetStatisticResponse,
    RecallMsgBody,
    SendMsgBody,
    SendMsgOnEventBody,
    SendMsgOnEventResponse,
    SendMsgResponse,
    SyncMsgBody,
    SyncMsgResponse,
)
from .. import WorkAPI


class KfAPI(WorkAPI):
    """企业微信 kf.kf 资源."""

    def add_contact_way(
        self, **fields: Unpack[AddContactWayBody]
    ) -> AddContactWayResponse:
        """接口英文名：add_contact_way.

        该接口用于获取客服账号链接。

        https://developer.work.weixin.qq.com/document/path/94751

        Args:
            **fields: AddContactWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id。

        Returns:
            AddContactWayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/add_contact_way",
            json=self._checked_body(AddContactWayBody, fields),
            result_processor=response_parser(AddContactWayResponse),
        )

    def get_corp_statistic(
        self, **fields: Unpack[GetCorpStatisticBody]
    ) -> GetCorpStatisticResponse:
        """接口英文名：get_corp_statistic.

        该接口用于获取「客户数据统计」企业汇总数据。

        https://developer.work.weixin.qq.com/document/path/95489

        Args:
            **fields: GetCorpStatisticBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id、start_time、end_time。

        Returns:
            GetCorpStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_corp_statistic",
            json=self._checked_body(GetCorpStatisticBody, fields),
            result_processor=response_parser(GetCorpStatisticResponse),
        )

    def get_servicer_statistic(
        self, **fields: Unpack[GetServicerStatisticBody]
    ) -> GetServicerStatisticResponse:
        """接口英文名：get_servicer_statistic.

        该接口用于获取「客户数据统计」接待人员明细数据。

        https://developer.work.weixin.qq.com/document/path/95490

        Args:
            **fields: GetServicerStatisticBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id、start_time、end_time。

        Returns:
            GetServicerStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_servicer_statistic",
            json=self._checked_body(GetServicerStatisticBody, fields),
            result_processor=response_parser(GetServicerStatisticResponse),
        )

    def get_statistic(self, **fields: Unpack[GetStatisticBody]) -> GetStatisticResponse:
        """接口英文名：get_statistic.

        该接口用于获取客服数据统计。

        https://developer.work.weixin.qq.com/document/path/99367

        Args:
            **fields: GetStatisticBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            GetStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_statistic",
            json=self._checked_body(GetStatisticBody, fields),
            result_processor=response_parser(GetStatisticResponse),
        )

    def recall_msg(self, **fields: Unpack[RecallMsgBody]) -> StatusResponse:
        """接口英文名：recall_msg.

        该接口用于撤回消息。

        https://developer.work.weixin.qq.com/document/path/96020

        Args:
            **fields: RecallMsgBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 msg_id、open_kf_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/recall_msg",
            json=self._checked_body(RecallMsgBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def send_msg(self, **fields: Unpack[SendMsgBody]) -> SendMsgResponse:
        """接口英文名：send_msg.

        该接口用于发送消息。

        https://developer.work.weixin.qq.com/document/path/94744

        Args:
            **fields: SendMsgBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            SendMsgResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/send_msg",
            json=self._checked_body(SendMsgBody, fields),
            result_processor=response_parser(SendMsgResponse),
        )

    def send_msg_on_event(
        self, **fields: Unpack[SendMsgOnEventBody]
    ) -> SendMsgOnEventResponse:
        """接口英文名：send_msg_on_event.

        该接口用于发送欢迎语等事件响应消息。

        文字消息提供 text，菜单消息提供 msg_menu。

        https://developer.work.weixin.qq.com/document/path/95122

        Args:
            **fields: SendMsgOnEventBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 code、msg_type。

        Returns:
            SendMsgOnEventResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        msg_type = fields.get("msg_type", fields.get("msgtype"))
        content_field = "msg_menu" if msg_type == "msgmenu" else msg_type
        return self._request(
            "POST",
            "/cgi-bin/kf/send_msg_on_event",
            json=self._checked_body(
                SendMsgOnEventBody,
                fields,
                required=(content_field,) if msg_type in ("text", "msgmenu") else (),
            ),
            result_processor=response_parser(SendMsgOnEventResponse),
        )

    def sync_msg(self, **fields: Unpack[SyncMsgBody]) -> SyncMsgResponse:
        """接口英文名：sync_msg.

        该接口用于接收消息和事件。

        https://developer.work.weixin.qq.com/document/path/94745

        Args:
            **fields: SyncMsgBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            SyncMsgResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/sync_msg",
            json=wire_body(SyncMsgBody, fields),
            result_processor=response_parser(SyncMsgResponse),
        )
