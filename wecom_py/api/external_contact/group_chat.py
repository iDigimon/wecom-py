"""客户群、进群方式与统计接口."""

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
    OpenGidToChatIdBody,
    OpenGidToChatIdResponse,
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
    """管理客户群、进群方式与统计."""

    def add_join_way(self, **fields: Unpack[AddJoinWayBody]) -> AddJoinWayResponse:
        """接口英文名：add_join_way.

        该接口用于配置客户群进群方式。

        https://developer.work.weixin.qq.com/document/path/92229

        Args:
            **fields: AddJoinWayBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                scene: 必填。场景。1 - 群的小程序插件2 - 群的二维码插件。
                chat_id_list: 必填。使用此配置的客户群 ID 列表，最多 5 个。普通应用取当前群 ID，营销获客类应用通过选择客户群取得。
                remark: 联系方式的备注信息，用于助记，超过30个字符将被截断。
                auto_create_room: 当群满了后，是否自动新建群。0-否；1-是。 默认为1。
                room_base_name: 自动建群的群名前缀，当auto_create_room为1时有效。最长40个utf8字符。
                room_base_id: 自动建群的群起始序号，当auto_create_room为1时有效。
                state: 企业自定义的state参数，用于区分不同的入群渠道。
                    不超过30个UTF-8字符如果有设置此参数，在调用获取客户群详情接口时会返回每个群成员对应的该参数值，详见文末。
                mark_source: 是否标记客户添加来源为该应用创建的「加入群聊」, 默认值为true; 仅对「营销获客」应用生效。
                room_template_id: 群模版id，如配置了群模板id，则会忽略room_base_name/room_base_id这两个字段，
                    以群模板配置为准。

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
            **fields: DelJoinWayBody 定义的关键字参数。
                config_id: 必填。配置id。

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
            **fields: GetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chat_id: 必填。客户群ID。
                need_name: 是否需要返回群成员的名字group_chat.member_list.name。0-不返回；1-返回。默认不返回。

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
            **fields: GetJoinWayBody 定义的关键字参数。
                config_id: 必填。配置id。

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

        该接口用于查询客户群成员的新 external_userid。

        自建应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: GetNewExternalUserIdBody 定义的关键字参数。
                chat_id: 必填。客户群ID。
                external_user_id_list: 必填。旧外部联系人id列表，建议200个，最多不超过1000个，
                    协议字段 external_userid_list。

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
            **fields: GetRoomTemplateListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值100，默认值100。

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

    def get_statistic(self, **fields: Unpack[StatisticBody]) -> StatisticResponse:
        """接口英文名：statistic.

        该接口用于按群主统计客户群数据。

        https://developer.work.weixin.qq.com/document/path/92133

        Args:
            **fields: StatisticBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                day_begin_time: 必填。起始日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                day_end_time: 结束日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                    如果不填，默认同 day_begin_time（即默认取一天的数据）。
                owner_filter: 群主过滤。
                    如果不填，表示获取应用可见范围内全部群主的数据（但是不建议这么用，如果可见范围人数超过1000人，为了防止数据包过大，
                    会报错 81017）。可传 userid_list。
                order_by: 排序方式。1 - 新增群的数量2 - 群总数3 - 新增群人数4 - 群总人数默认为1。
                order_asc: 是否升序。0-否；1-是。默认降序。
                offset: 分页，偏移量, 默认为0。
                limit: 分页，预期请求的数据量，默认为500，取值范围 1 ~ 1000。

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

    def get_statistic_group_by_day(
        self, **fields: Unpack[StatisticGroupByDayBody]
    ) -> StatisticGroupByDayResponse:
        """接口英文名：statistic_group_by_day.

        该接口用于按自然日统计客户群数据。

        https://developer.work.weixin.qq.com/document/path/92133

        Args:
            **fields: StatisticGroupByDayBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                day_begin_time: 必填。起始日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                day_end_time: 结束日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                    如果不填，默认同 day_begin_time（即默认取一天的数据）。
                owner_filter: 群主过滤。
                    如果不填，表示获取应用可见范围内全部群主的数据（但是不建议这么用，如果可见范围人数超过1000人，为了防止数据包过大，
                    会报错 81017）。可传 userid_list。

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

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取客户群列表。

        https://developer.work.weixin.qq.com/document/path/92120

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                limit: 必填。分页，预期请求的数据量，取值范围 1 ~ 1000。
                status_filter: 客户群跟进状态过滤。0 - 所有列表(即不过滤)1 - 离职待继承2 - 离职继承中3 - 离职继承完成默认为0。
                owner_filter: 按客户群群主筛选的条件。可传 userid_list。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用不填。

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
            **fields: OnJobTransferBody 定义的关键字参数。
                chat_id_list: 必填。需要转群主的客户群ID列表。取值范围： 1 ~ 100。
                new_owner: 必填。新群主ID。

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

    def open_gid_to_chat_id(
        self, **fields: Unpack[OpenGidToChatIdBody]
    ) -> OpenGidToChatIdResponse:
        """接口英文名：opengid_to_chatid.

        该接口用于客户群opengid转换。

        https://developer.work.weixin.qq.com/document/path/94822

        Args:
            **fields: OpenGidToChatIdBody 定义的关键字参数。
                open_gid: 必填。小程序在微信获取到的群ID，协议字段 opengid。

        Returns:
            OpenGidToChatIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/opengid_to_chatid",
            json=self._checked_body(OpenGidToChatIdBody, fields),
            result_processor=response_parser(OpenGidToChatIdResponse),
        )

    def transfer(self, **fields: Unpack[TransferBody]) -> TransferResponse:
        """接口英文名：transfer.

        该接口用于分配离职成员的客户群。

        https://developer.work.weixin.qq.com/document/path/92127

        Args:
            **fields: TransferBody 定义的关键字参数。
                chat_id_list: 必填。需要转群主的客户群ID列表。取值范围： 1 ~ 100。
                new_owner: 必填。新群主ID。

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
            **fields: UpdateJoinWayBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                config_id: 必填。配置id。
                scene: 必填。场景。1 - 群的小程序插件2 - 群的二维码插件。
                chat_id_list: 必填。使用此配置的客户群 ID 列表，最多 5 个。普通应用取当前群 ID，营销获客类应用通过选择客户群取得。
                remark: 联系方式的备注信息，用于助记，超过30个字符将被截断。
                auto_create_room: 当群满了后，是否自动新建群。0-否；1-是。 默认为1。
                room_base_name: 自动建群的群名前缀，当auto_create_room为1时有效。最长40个utf8字符。
                room_base_id: 自动建群的群起始序号，当auto_create_room为1时有效。
                state: 企业自定义的state参数，用于区分不同的入群渠道。
                    不超过30个UTF-8字符如果有设置此参数，在调用获取客户群详情接口时会返回每个群成员对应的该参数值，详见文末。
                mark_source: 是否标记客户添加来源为该应用创建的「加入群聊」, 默认值为true; 仅对「营销获客」应用生效。
                room_template_id: 群模版id，如配置了群模板id，则会忽略room_base_name/room_base_id这两个字段，
                    以群模板配置为准。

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
