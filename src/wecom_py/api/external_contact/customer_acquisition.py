"""企业微信 external_contact.customer_acquisition 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.responses import response_parser
from ...models.external_contact.customer_acquisition import (
    CreateLinkBody,
    CreateLinkResponse,
    CreateOnceKeyBody,
    CreateOnceKeyResponse,
    CustomerBody,
    CustomerResponse,
    DeleteLinkBody,
    GetBody,
    GetChatInfoBody,
    GetChatInfoResponse,
    GetCompAuthInfoResponse,
    GetResponse,
    ListLinkBody,
    ListLinkResponse,
    StatisticBody,
    StatisticResponse,
    UpdateLinkBody,
)
from .. import WorkAPI


class CustomerAcquisitionAPI(WorkAPI):
    """企业微信 external_contact.customer_acquisition 资源."""

    def create_link(self, **fields: Unpack[CreateLinkBody]) -> CreateLinkResponse:
        """接口英文名：create_link.

        该接口用于创建获客链接。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: CreateLinkBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 link_name。

        Returns:
            CreateLinkResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/create_link",
            json=self._checked_body(CreateLinkBody, fields),
            result_processor=response_parser(CreateLinkResponse),
        )

    def create_once_key(
        self, **fields: Unpack[CreateOnceKeyBody]
    ) -> CreateOnceKeyResponse:
        """接口英文名：create_once_key.

        该接口用于生成代支付key。

        https://developer.work.weixin.qq.com/document/path/99603

        Args:
            **fields: CreateOnceKeyBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 link_id。

        Returns:
            CreateOnceKeyResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/create_once_key",
            json=self._checked_body(CreateOnceKeyBody, fields),
            result_processor=response_parser(CreateOnceKeyResponse),
        )

    def customer(self, **fields: Unpack[CustomerBody]) -> CustomerResponse:
        """接口英文名：customer.

        该接口用于获取由获客链接添加的客户信息。

        https://developer.work.weixin.qq.com/document/path/97298

        Args:
            **fields: CustomerBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 link_id。

        Returns:
            CustomerResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/customer",
            json=self._checked_body(CustomerBody, fields),
            result_processor=response_parser(CustomerResponse),
        )

    def delete_link(self, **fields: Unpack[DeleteLinkBody]) -> StatusResponse:
        """接口英文名：delete_link.

        该接口用于删除获客链接。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: DeleteLinkBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 link_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/delete_link",
            json=self._checked_body(DeleteLinkBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取获客链接详情。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: GetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 link_id。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    def get_chat_info(self, **fields: Unpack[GetChatInfoBody]) -> GetChatInfoResponse:
        """接口英文名：get_chat_info.

        该接口用于获取成员多次收消息详情。

        https://developer.work.weixin.qq.com/document/path/100130

        Args:
            **fields: GetChatInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chat_key。

        Returns:
            GetChatInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get_chat_info",
            json=self._checked_body(GetChatInfoBody, fields),
            result_processor=response_parser(GetChatInfoResponse),
        )

    def get_comp_auth_info(self, **fields: JSONValue) -> GetCompAuthInfoResponse:
        """接口英文名：get_comp_auth_info.

        该接口用于获取组件授权信息。

        https://developer.work.weixin.qq.com/document/path/99610

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            GetCompAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get_comp_auth_info",
            json=validate_json_object(fields),
            result_processor=response_parser(GetCompAuthInfoResponse),
        )

    def list_link(self, **fields: Unpack[ListLinkBody]) -> ListLinkResponse:
        """接口英文名：list_link.

        该接口用于获取获客链接列表。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: ListLinkBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListLinkResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/list_link",
            json=wire_body(ListLinkBody, fields),
            result_processor=response_parser(ListLinkResponse),
        )

    def statistic(self, **fields: Unpack[StatisticBody]) -> StatisticResponse:
        """接口英文名：statistic.

        该接口用于查询链接使用详情。

        https://developer.work.weixin.qq.com/document/path/97375

        Args:
            **fields: StatisticBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 link_id、start_time、end_time。

        Returns:
            StatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/statistic",
            json=self._checked_body(StatisticBody, fields),
            result_processor=response_parser(StatisticResponse),
        )

    def update_link(self, **fields: Unpack[UpdateLinkBody]) -> StatusResponse:
        """接口英文名：update_link.

        该接口用于编辑获客链接。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: UpdateLinkBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 link_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/update_link",
            json=self._checked_body(UpdateLinkBody, fields),
            result_processor=response_parser(StatusResponse),
        )
