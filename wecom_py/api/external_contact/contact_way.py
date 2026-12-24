"""客户联系「联系我」配置与临时会话接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.external_contact.contact_way import (
    AddContactWayBody,
    AddContactWayResponse,
    CloseTempChatBody,
    DelContactWayBody,
    GetContactWayBody,
    GetContactWayResponse,
    ListContactWayBody,
    ListContactWayResponse,
    UpdateContactWayBody,
    _check_contact_way,
)
from .. import WorkAPI


class ContactWayAPI(WorkAPI):
    """管理客户联系「联系我」配置与临时会话."""

    def add_contact_way(
        self, **fields: Unpack[AddContactWayBody]
    ) -> AddContactWayResponse:
        """接口英文名：add_contact_way.

        该接口用于配置客户联系「联系我」方式。

        type 为 1 时 user 必须恰好包含一名成员。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: AddContactWayBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                type: 必填。联系方式类型,1-单人, 2-多人。
                scene: 必填。场景，1-在小程序中联系，2-通过二维码联系。
                style: 在小程序中联系时使用的控件样式。
                remark: 联系方式的备注信息，用于助记，不超过30个字符。
                skip_verify: 外部客户添加时是否无需验证，默认为true。
                state: 标识客户添加渠道的自定义字符串，最多 30 个字符。
                user: 使用该联系方式的用户userID列表，在type为1时为必填，且只能有一个。
                party: 使用该联系方式的部门id列表，只在type为2时有效。
                is_temp: 是否临时会话模式，true表示使用临时会话模式，默认为false。
                expires_in: 临时会话二维码有效期，以秒为单位。该参数仅在is_temp为true时有效，默认7天，最多为14天。
                chat_expires_in: 临时会话有效期，以秒为单位。该参数仅在is_temp为true时有效，默认为添加好友后24小时，最多为14天。
                union_id: 可进行临时会话的客户unionid，该参数仅在is_temp为true时有效，如不指定则不进行限制，
                    协议字段 unionid。
                is_exclusive: 是否开启同一外部企业客户只能添加同一个员工，默认为否，开启后，同一个企业的客户会优先添加到同一个跟进人。
                mark_source: 是否标记客户添加来源为该应用创建的「联系我」, 默认为true; 仅对「营销获客」应用生效。
                conclusions: 临时会话结束后自动发送给客户的结束语，仅 is_temp 为 True 时有效。
                    可传 text、image、link 等。

        Returns:
            AddContactWayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_contact_way",
            json=self._checked_body(
                AddContactWayBody,
                fields,
                check=_check_contact_way,
            ),
            result_processor=response_parser(AddContactWayResponse),
        )

    def close_temp_chat(self, **fields: Unpack[CloseTempChatBody]) -> StatusResponse:
        """接口英文名：close_temp_chat.

        该接口用于结束临时会话。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: CloseTempChatBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。
                external_user_id: 必填。客户的外部联系人userid，协议字段 external_userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/close_temp_chat",
            json=self._checked_body(CloseTempChatBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def del_contact_way(self, **fields: Unpack[DelContactWayBody]) -> StatusResponse:
        """接口英文名：del_contact_way.

        该接口用于删除企业已配置的「联系我」方式。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: DelContactWayBody 定义的关键字参数。
                config_id: 必填。新增联系方式的配置id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_contact_way",
            json=self._checked_body(DelContactWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_contact_way(
        self, **fields: Unpack[GetContactWayBody]
    ) -> GetContactWayResponse:
        """接口英文名：get_contact_way.

        该接口用于获取企业已配置的「联系我」方式。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: GetContactWayBody 定义的关键字参数。
                config_id: 必填。新增联系方式的配置id。

        Returns:
            GetContactWayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_contact_way",
            json=self._checked_body(GetContactWayBody, fields),
            result_processor=response_parser(GetContactWayResponse),
        )

    def list_contact_way(
        self, **fields: Unpack[ListContactWayBody]
    ) -> ListContactWayResponse:
        """接口英文名：list_contact_way.

        该接口用于获取企业已配置的「联系我」列表。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: ListContactWayBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 「联系我」创建起始时间戳, 默认为90天前。
                end_time: 「联系我」创建结束时间戳, 默认为当前时间。
                cursor: 分页查询使用的游标，为上次请求返回的 next_cursor。
                limit: 每次查询的分页大小，默认为100条，最多支持1000条。

        Returns:
            ListContactWayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/list_contact_way",
            json=wire_body(ListContactWayBody, fields),
            result_processor=response_parser(ListContactWayResponse),
        )

    def update_contact_way(
        self, **fields: Unpack[UpdateContactWayBody]
    ) -> StatusResponse:
        """接口英文名：update_contact_way.

        该接口用于更新企业已配置的「联系我」方式。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: UpdateContactWayBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                config_id: 必填。新增联系方式的配置id。
                remark: 联系方式的备注信息，用于助记，不超过30个字符。
                skip_verify: 外部客户添加时是否无需验证，默认为true。
                style: 在小程序中联系时使用的控件样式。
                state: 标识客户添加渠道的自定义字符串，最多 30 个字符。
                user: 使用该联系方式的用户userID列表，在type为1时为必填，且只能有一个。
                party: 使用该联系方式的部门id列表，只在type为2时有效。
                expires_in: 临时会话二维码有效期，以秒为单位。该参数仅在is_temp为true时有效，默认7天，最多为14天。
                chat_expires_in: 临时会话有效期，以秒为单位。该参数仅在is_temp为true时有效，默认为添加好友后24小时，最多为14天。
                union_id: 可进行临时会话的客户unionid，该参数仅在is_temp为true时有效，如不指定则不进行限制，
                    协议字段 unionid。
                mark_source: 是否标记客户添加来源为该应用创建的「联系我」, 默认为true; 仅对「营销获客」应用生效。
                conclusions: 临时会话结束后自动发送给客户的结束语，仅 is_temp 为 True 时有效。
                    可传 text、image、link 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/update_contact_way",
            json=self._checked_body(UpdateContactWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )
