"""获客链接、授权与使用额度接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import JSONValue, StatusResponse
from ...core.responses import response_parser
from ...models.external_contact.customer_acquisition import (
    CreateLinkBody,
    CreateLinkResponse,
    CreateOnceKeyBody,
    CreateOnceKeyResponse,
    CustomerAcquisitionQuotaResponse,
    CustomerBody,
    CustomerResponse,
    DeleteLinkBody,
    GetBody,
    GetChatInfoBody,
    GetChatInfoResponse,
    GetCompAuthInfoResponse,
    GetPermitResponse,
    GetResponse,
    ListLinkBody,
    ListLinkResponse,
    StatisticBody,
    StatisticResponse,
    UpdateLinkBody,
)
from .. import WorkAPI


class CustomerAcquisitionAPI(WorkAPI):
    """管理获客链接、授权与使用额度."""

    def create_link(self, **fields: Unpack[CreateLinkBody]) -> CreateLinkResponse:
        """接口英文名：create_link.

        该接口用于创建获客链接。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: CreateLinkBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                link_name: 必填。链接名称,最长为30个字符。
                range: 业务规则适用的成员或部门范围。可传 user_list、department_list。
                skip_verify: 是否无需验证，默认为true。
                priority_option: 获客链接的优先分配选项。可传 priority_type、priority_userid_list。
                mark_source: 是否标记客户添加来源为该应用创建的获客链接, 默认值为true; 仅对「营销获客」应用生效。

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

        须使用获客助手组件的授权企业凭据，且企业授权时须选择服务商代支付模式。

        https://developer.work.weixin.qq.com/document/path/99603

        Args:
            **fields: CreateOnceKeyBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                link_id: 必填。获客链接id。
                key_num: 生成的代支付key数量，默认100，最大可填写1000。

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
            identities=("third-party",),
            result_processor=response_parser(CreateOnceKeyResponse),
        )

    def delete_link(self, **fields: Unpack[DeleteLinkBody]) -> StatusResponse:
        """接口英文名：delete_link.

        该接口用于删除获客链接。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: DeleteLinkBody 定义的关键字参数。
                link_id: 必填。获客链接id。需要是当前应用创建。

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
            **fields: GetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                link_id: 必填。获客链接id。需要是当前应用创建。
                extra: 需要额外获取的获客信息。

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
            **fields: GetChatInfoBody 定义的关键字参数。
                chat_key: 必填。中回调的会话信息凭据ChatKey，回调后30分钟内有效。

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

        须使用获客助手组件的授权企业凭据。

        https://developer.work.weixin.qq.com/document/path/99610

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetCompAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/get_comp_auth_info",
            json=self._extension_body(fields),
            identities=("third-party",),
            result_processor=response_parser(GetCompAuthInfoResponse),
        )

    def get_customer(self, **fields: Unpack[CustomerBody]) -> CustomerResponse:
        """接口英文名：customer.

        该接口用于获取由获客链接添加的客户信息。

        https://developer.work.weixin.qq.com/document/path/97298

        Args:
            **fields: CustomerBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                link_id: 必填。获客链接id。需要是当前应用创建。
                limit: 返回的最大记录数，整型，最大值1000。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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

    def get_permit(self) -> GetPermitResponse:
        """接口英文名：get_permit.

        该接口用于获取客户可建联成员。

        自建应用、代开发应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/101146

        Returns:
            GetPermitResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/customer_acquisition_app/get_permit",
            allow_retry=True,
            unsupported=("self-built", "customized"),
            result_processor=response_parser(GetPermitResponse),
        )

    def get_quota(self) -> CustomerAcquisitionQuotaResponse:
        """接口英文名：customer_acquisition_quota.

        该接口用于查询获客助手剩余额度。

        https://developer.work.weixin.qq.com/document/path/97375

        Returns:
            CustomerAcquisitionQuotaResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/customer_acquisition_quota",
            allow_retry=True,
            result_processor=response_parser(CustomerAcquisitionQuotaResponse),
        )

    def get_statistic(self, **fields: Unpack[StatisticBody]) -> StatisticResponse:
        """接口英文名：statistic.

        该接口用于查询获客链接使用详情。

        查询跨度不能超过30天。

        https://developer.work.weixin.qq.com/document/path/97375
        https://developer.work.weixin.qq.com/document/path/99483

        Args:
            **fields: StatisticBody 定义的关键字参数。
                link_id: 必填。获客链接的id。
                start_time: 必填。统计起始时间戳。
                end_time: 必填。统计结束时间戳。

        Returns:
            StatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/customer_acquisition/statistic",
            json=self._checked_body(
                StatisticBody,
                fields,
                max_days=30,
            ),
            result_processor=response_parser(StatisticResponse),
        )

    def list_link(self, **fields: Unpack[ListLinkBody]) -> ListLinkResponse:
        """接口英文名：list_link.

        该接口用于获取获客链接列表。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: ListLinkBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                limit: 返回的最大记录数，整型，最大值100。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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

    def update_link(self, **fields: Unpack[UpdateLinkBody]) -> StatusResponse:
        """接口英文名：update_link.

        该接口用于编辑获客链接。

        https://developer.work.weixin.qq.com/document/path/97297

        Args:
            **fields: UpdateLinkBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                link_id: 必填。获客链接id。需要是当前应用创建。
                link_name: 链接名称,最长为30个字符。
                range: 业务规则适用的成员或部门范围。可传 user_list、department_list。
                skip_verify: 是否无需验证，默认为true。
                priority_option: 获客链接的优先分配选项。可传 priority_type、priority_userid_list。
                mark_source: 是否标记客户添加来源为该应用创建的获客链接, 默认值为true; 仅对「营销获客」应用生效。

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
