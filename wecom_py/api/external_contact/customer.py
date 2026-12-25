"""客户资料、跟进与在职接替接口."""

from typing import Optional

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.external_contact.customer import (
    BatchToExternalUserIdBody,
    BatchToExternalUserIdResponse,
    CheckFollowUserBody,
    CheckFollowUserResponse,
    ContactListBody,
    ContactListResponse,
    ConvertToOpenIdBody,
    ConvertToOpenIdResponse,
    FromServiceExternalUserIdBody,
    FromServiceExternalUserIdResponse,
    GetByUserBody,
    GetByUserResponse,
    GetFollowUserListResponse,
    GetNewExternalUserIdBody,
    GetNewExternalUserIdResponse,
    GetResponse,
    GetUnassignedListBody,
    GetUnassignedListResponse,
    GetUserBehaviorDataBody,
    GetUserBehaviorDataResponse,
    ListResponse,
    RemarkBody,
    SendWelcomeMsgBody,
    ToServiceExternalUserIdBody,
    ToServiceExternalUserIdResponse,
    TransferBody,
    TransferCustomerBody,
    TransferCustomerResponse,
    TransferResultBody,
    TransferResultResponse,
)
from ...models.query import ExternalContactParams, UserIdParams
from .. import WorkAPI


class CustomerAPI(WorkAPI):
    """查询和维护客户资料，处理客户跟进与转接."""

    def batch_get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user.

        该接口用于批量获取客户详情。

        https://developer.work.weixin.qq.com/document/path/92994

        Args:
            **fields: GetByUserBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id_list: 必填。企业成员的userid列表，字符串类型，最多支持100个，协议字段 userid_list。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取最大值。

        Returns:
            GetByUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/batch/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )

    def batch_to_external_user_id(
        self, **fields: Unpack[BatchToExternalUserIdBody]
    ) -> BatchToExternalUserIdResponse:
        """接口英文名：batch_to_external_userid.

        该接口用于手机号转外部联系人ID。

        https://developer.work.weixin.qq.com/document/path/92506

        Args:
            **fields: BatchToExternalUserIdBody 定义的关键字参数。
                mobiles: 必填。家长手机号列表，最多支持100个。

        Returns:
            BatchToExternalUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/batch_to_external_userid",
            json=self._checked_body(BatchToExternalUserIdBody, fields),
            result_processor=response_parser(BatchToExternalUserIdResponse),
        )

    def check_follow_user(
        self, **fields: Unpack[CheckFollowUserBody]
    ) -> CheckFollowUserResponse:
        """接口英文名：check_follow_user.

        该接口用于检查用户是否配置了客户联系功能使用权限。

        https://developer.work.weixin.qq.com/document/path/96312

        Args:
            **fields: CheckFollowUserBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 成员标识，协议字段 userid。
                party_id: 部门id，协议字段 partyid。

        Returns:
            CheckFollowUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/check_follow_user",
            json=wire_body(CheckFollowUserBody, fields),
            result_processor=response_parser(CheckFollowUserResponse),
        )

    def contact_list(self, **fields: Unpack[ContactListBody]) -> ContactListResponse:
        """接口英文名：contact_list.

        该接口用于获取已服务的外部联系人。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99434

        Args:
            **fields: ContactListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，默认为1000。

        Returns:
            ContactListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/contact_list",
            json=wire_body(ContactListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ContactListResponse),
        )

    def convert_to_open_id(
        self, **fields: Unpack[ConvertToOpenIdBody]
    ) -> ConvertToOpenIdResponse:
        """接口英文名：convert_to_openid.

        该接口用于外部联系人openid转换。

        https://developer.work.weixin.qq.com/document/path/92323

        Args:
            **fields: ConvertToOpenIdBody 定义的关键字参数。
                external_user_id: 必填。外部联系人的userid，注意不是企业成员的账号，协议字段 external_userid。

        Returns:
            ConvertToOpenIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/convert_to_openid",
            json=self._checked_body(ConvertToOpenIdBody, fields),
            result_processor=response_parser(ConvertToOpenIdResponse),
        )

    def from_service_external_user_id(
        self, **fields: Unpack[FromServiceExternalUserIdBody]
    ) -> FromServiceExternalUserIdResponse:
        """接口英文名：from_service_external_userid.

        该接口用于将代开发或第三方应用的客户 ID 转为自建应用的客户 ID。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/95884

        Args:
            **fields: FromServiceExternalUserIdBody 定义的关键字参数。
                external_user_id: 必填。服务商主体的external_userid，必须是source_agentid对应的应用所获取，
                    协议字段 external_userid。
                source_agent_id: 必填。企业授权的代开发自建应用或第三方应用的agentid，协议字段 source_agentid。

        Returns:
            FromServiceExternalUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/from_service_external_userid",
            json=self._checked_body(FromServiceExternalUserIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(FromServiceExternalUserIdResponse),
        )

    @renamed_keywords(external_userid="external_user_id")
    def get(
        self, *, external_user_id: str, cursor: Optional[str] = None
    ) -> GetResponse:
        """接口英文名：get.

        该接口用于获取客户详情。

        https://developer.work.weixin.qq.com/document/path/92114

        Args:
            external_user_id: 要查询的外部联系人 ID。
            cursor: 翻页游标，首次查询可省略，续页传上次返回的 next_cursor。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get",
            allow_retry=True,
            params=ExternalContactParams(
                external_user_id=external_user_id, cursor=cursor
            ).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_follow_user_list(self) -> GetFollowUserListResponse:
        """接口英文名：get_follow_user_list.

        该接口用于获取配置了客户联系功能的成员列表。

        https://developer.work.weixin.qq.com/document/path/92571

        Returns:
            GetFollowUserListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_follow_user_list",
            allow_retry=True,
            result_processor=response_parser(GetFollowUserListResponse),
        )

    def get_new_external_user_id(
        self, **fields: Unpack[GetNewExternalUserIdBody]
    ) -> GetNewExternalUserIdResponse:
        """接口英文名：get_new_external_userid.

        该接口用于查询客户的新 external_userid。

        自建应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: GetNewExternalUserIdBody 定义的关键字参数。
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
            "/cgi-bin/externalcontact/get_new_external_userid",
            json=self._checked_body(GetNewExternalUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetNewExternalUserIdResponse),
        )

    def get_transfer_result(
        self, **fields: Unpack[TransferResultBody]
    ) -> TransferResultResponse:
        """接口英文名：transfer_result.

        该接口用于查询在职成员的客户接替状态。

        https://developer.work.weixin.qq.com/document/path/94088

        Args:
            **fields: TransferResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                handover_user_id: 必填。原添加成员的userid，协议字段 handover_userid。
                takeover_user_id: 必填。接替成员的userid，协议字段 takeover_userid。
                cursor: 分页查询的cursor，每个分页返回的数据不会超过1000条；不填或为空表示获取第一个分页。

        Returns:
            TransferResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/transfer_result",
            json=self._checked_body(TransferResultBody, fields),
            result_processor=response_parser(TransferResultResponse),
        )

    def get_unassigned_list(
        self, **fields: Unpack[GetUnassignedListBody]
    ) -> GetUnassignedListResponse:
        """接口英文名：get_unassigned_list.

        该接口用于获取待分配的离职成员列表。

        https://developer.work.weixin.qq.com/document/path/92124

        Args:
            **fields: GetUnassignedListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 分页查询游标，字符串类型，适用于数据量较大的情况，如果使用该参数则无需填写page_id，该参数由上一次调用返回。
                page_size: 每次返回的最大记录数，默认为1000，最大值为1000。
                page_id: 查询待分配离职成员的分页标识。

        Returns:
            GetUnassignedListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_unassigned_list",
            json=wire_body(GetUnassignedListBody, fields),
            result_processor=response_parser(GetUnassignedListResponse),
        )

    def get_user_behavior_data(
        self, **fields: Unpack[GetUserBehaviorDataBody]
    ) -> GetUserBehaviorDataResponse:
        """接口英文名：get_user_behavior_data.

        该接口用于获取「联系客户统计」数据。

        https://developer.work.weixin.qq.com/document/path/92132

        Args:
            **fields: GetUserBehaviorDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。数据起始时间。
                end_time: 必填。数据结束时间。
                user_id: 成员标识，协议字段 userid。
                party_id: 部门ID列表，最多100个，协议字段 partyid。

        Returns:
            GetUserBehaviorDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_user_behavior_data",
            json=self._checked_body(GetUserBehaviorDataBody, fields),
            result_processor=response_parser(GetUserBehaviorDataResponse),
        )

    @renamed_keywords(userid="user_id")
    def list(self, *, user_id: str) -> ListResponse:
        """接口英文名：list.

        该接口用于获取客户列表。

        https://developer.work.weixin.qq.com/document/path/92113

        Args:
            user_id: 要获取客户列表的企业成员 UserID。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/list",
            allow_retry=True,
            params=UserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    def remark(self, **fields: Unpack[RemarkBody]) -> StatusResponse:
        """接口英文名：remark.

        该接口用于修改客户备注信息。

        https://developer.work.weixin.qq.com/document/path/92115

        Args:
            **fields: RemarkBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                external_user_id: 必填。外部联系人userid，协议字段 external_userid。
                remark: 此用户对外部联系人的备注，最多20个字符。
                description: 此用户对外部联系人的描述，最多150个字符。
                remark_company: 此用户对外部联系人备注的所属公司名称，最多20个字符。
                remark_mobiles: 此用户对外部联系人备注的手机号。
                remark_pic_media_id: 备注图片的mediaid，协议字段 remark_pic_mediaid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/remark",
            json=self._checked_body(RemarkBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def send_welcome_msg(self, **fields: Unpack[SendWelcomeMsgBody]) -> StatusResponse:
        """接口英文名：send_welcome_msg.

        该接口用于发送新客户欢迎语。

        text 和 attachments 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/92137

        Args:
            **fields: SendWelcomeMsgBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                welcome_code: 必填。通过推送给企业的发送欢迎语的凭证，有效期为20秒。
                text: 文本消息内容。须含 content。
                attachments: 附件，最多可添加9个附件。每项可传 msgtype、image、link 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/send_welcome_msg",
            json=self._checked_body(
                SendWelcomeMsgBody,
                fields,
                any_of=("text", "attachments"),
            ),
            result_processor=response_parser(StatusResponse),
        )

    def to_service_external_user_id(
        self, **fields: Unpack[ToServiceExternalUserIdBody]
    ) -> ToServiceExternalUserIdResponse:
        """接口英文名：to_service_external_userid.

        该接口用于将代开发应用的客户 ID 转为服务商第三方应用的客户 ID。

        https://developer.work.weixin.qq.com/document/path/95195

        Args:
            **fields: ToServiceExternalUserIdBody 定义的关键字参数。
                external_user_id: 必填。代开发自建应用获取到的外部联系人ID，协议字段 external_userid。

        Returns:
            ToServiceExternalUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/to_service_external_userid",
            json=self._checked_body(ToServiceExternalUserIdBody, fields),
            result_processor=response_parser(ToServiceExternalUserIdResponse),
        )

    def transfer(self, **fields: Unpack[TransferBody]) -> StatusResponse:
        """接口英文名：transfer.

        该接口用于离职成员的外部联系人再分配。

        https://developer.work.weixin.qq.com/document/path/92304

        Args:
            **fields: TransferBody 定义的关键字参数。
                external_user_id: 必填。外部联系人的userid，注意不是企业成员的账号，协议字段 external_userid。
                handover_user_id: 必填。离职成员的userid，协议字段 handover_userid。
                takeover_user_id: 必填。接替成员的userid，协议字段 takeover_userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/transfer",
            json=self._checked_body(TransferBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def transfer_customer(
        self, **fields: Unpack[TransferCustomerBody]
    ) -> TransferCustomerResponse:
        """接口英文名：transfer_customer.

        该接口用于分配在职成员的客户。

        https://developer.work.weixin.qq.com/document/path/92125

        Args:
            **fields: TransferCustomerBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                handover_user_id: 必填。原跟进成员的userid，协议字段 handover_userid。
                takeover_user_id: 必填。接替成员的userid，协议字段 takeover_userid。
                external_user_id: 必填。客户的external_userid列表，每次最多分配100个客户，
                    协议字段 external_userid。
                transfer_success_msg: 转移成功后发给客户的消息，最多200个字符，不填则使用默认文案。

        Returns:
            TransferCustomerResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/transfer_customer",
            json=self._checked_body(TransferCustomerBody, fields),
            result_processor=response_parser(TransferCustomerResponse),
        )
