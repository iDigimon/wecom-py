"""企业微信 external_contact.group_chat 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.external_contact.group_chat import (
    AddJoinWayBody,
    AddJoinWayResponse,
    DelJoinWayBody,
    GetBody,
    GetJoinWayBody,
    GetJoinWayResponse,
    GetNewExternalUserIdBody,
    GetNewExternalUserIdResponse,
    GetResponse,
    GetRoomTemplateListBody,
    GetRoomTemplateListResponse,
    ListBody,
    ListResponse,
    OnJobTransferBody,
    OnJobTransferResponse,
    StatisticBody,
    StatisticGroupByDayBody,
    StatisticGroupByDayResponse,
    StatisticResponse,
    TransferBody,
    TransferResponse,
    UpdateJoinWayBody,
)
from .. import WorkAPI


class GroupChatAPI(WorkAPI):
    """企业微信 external_contact.group_chat 资源."""

    def add_join_way(self, **fields: Unpack[AddJoinWayBody]) -> AddJoinWayResponse:
        """接口英文名：add_join_way.

        该接口用于配置客户群进群方式。

        https://developer.work.weixin.qq.com/document/path/92229

        Args:
            **fields: AddJoinWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 scene、chat_id_list。

        Returns:
            AddJoinWayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/add_join_way",
            json=self._checked_body(AddJoinWayBody, fields),
            result_processor=response_parser(AddJoinWayResponse),
        )

    def del_join_way(self, **fields: Unpack[DelJoinWayBody]) -> StatusResponse:
        """接口英文名：del_join_way.

        该接口用于删除客户群进群方式配置。

        https://developer.work.weixin.qq.com/document/path/92229

        Args:
            **fields: DelJoinWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 config_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/del_join_way",
            json=self._checked_body(DelJoinWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取客户群详情。

        https://developer.work.weixin.qq.com/document/path/92122

        Args:
            **fields: GetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chat_id。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    def get_join_way(self, **fields: Unpack[GetJoinWayBody]) -> GetJoinWayResponse:
        """接口英文名：get_join_way.

        该接口用于获取客户群进群方式配置。

        https://developer.work.weixin.qq.com/document/path/92229

        Args:
            **fields: GetJoinWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 config_id。

        Returns:
            GetJoinWayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get_join_way",
            json=self._checked_body(GetJoinWayBody, fields),
            result_processor=response_parser(GetJoinWayResponse),
        )

    def get_new_external_user_id(
        self, **fields: Unpack[GetNewExternalUserIdBody]
    ) -> GetNewExternalUserIdResponse:
        """接口英文名：get_new_external_userid.

        该接口用于转换客户群成员external_userid。

        自建应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: GetNewExternalUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chat_id、external_user_id_list。

        Returns:
            GetNewExternalUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get_new_external_userid",
            json=self._checked_body(GetNewExternalUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetNewExternalUserIdResponse),
        )

    def get_room_template_list(
        self, **fields: Unpack[GetRoomTemplateListBody]
    ) -> GetRoomTemplateListResponse:
        """接口英文名：get_room_template_list.

        该接口用于获取群模板列表。

        https://developer.work.weixin.qq.com/document/path/92229

        Args:
            **fields: GetRoomTemplateListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetRoomTemplateListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get_room_template_list",
            json=wire_body(GetRoomTemplateListBody, fields),
            result_processor=response_parser(GetRoomTemplateListResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取客户群列表。

        https://developer.work.weixin.qq.com/document/path/92120

        Args:
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 limit。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    def on_job_transfer(
        self, **fields: Unpack[OnJobTransferBody]
    ) -> OnJobTransferResponse:
        """接口英文名：onjob_transfer.

        该接口用于分配在职成员的客户群。

        https://developer.work.weixin.qq.com/document/path/95703

        Args:
            **fields: OnJobTransferBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chat_id_list、new_owner。

        Returns:
            OnJobTransferResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/onjob_transfer",
            json=self._checked_body(OnJobTransferBody, fields),
            result_processor=response_parser(OnJobTransferResponse),
        )

    def statistic(self, **fields: Unpack[StatisticBody]) -> StatisticResponse:
        """接口英文名：statistic.

        该接口用于按群主聚合的方式。

        https://developer.work.weixin.qq.com/document/path/92133

        Args:
            **fields: StatisticBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 day_begin_time。

        Returns:
            StatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/statistic",
            json=self._checked_body(StatisticBody, fields),
            result_processor=response_parser(StatisticResponse),
        )

    def statistic_group_by_day(
        self, **fields: Unpack[StatisticGroupByDayBody]
    ) -> StatisticGroupByDayResponse:
        """接口英文名：statistic_group_by_day.

        该接口用于按自然日聚合的方式。

        https://developer.work.weixin.qq.com/document/path/92133

        Args:
            **fields: StatisticGroupByDayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 day_begin_time。

        Returns:
            StatisticGroupByDayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/statistic_group_by_day",
            json=self._checked_body(StatisticGroupByDayBody, fields),
            result_processor=response_parser(StatisticGroupByDayResponse),
        )

    def transfer(self, **fields: Unpack[TransferBody]) -> TransferResponse:
        """接口英文名：transfer.

        该接口用于分配离职成员的客户群。

        https://developer.work.weixin.qq.com/document/path/92127

        Args:
            **fields: TransferBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chat_id_list、new_owner。

        Returns:
            TransferResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/transfer",
            json=self._checked_body(TransferBody, fields),
            result_processor=response_parser(TransferResponse),
        )

    def update_join_way(self, **fields: Unpack[UpdateJoinWayBody]) -> StatusResponse:
        """接口英文名：update_join_way.

        该接口用于更新客户群进群方式配置。

        https://developer.work.weixin.qq.com/document/path/92229

        Args:
            **fields: UpdateJoinWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 config_id、scene、chat_id_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/groupchat/update_join_way",
            json=self._checked_body(UpdateJoinWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )
