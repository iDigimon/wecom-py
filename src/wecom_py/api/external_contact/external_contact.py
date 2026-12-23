"""企业微信 external_contact.external_contact 接口."""

from typing import Optional

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.external_contact.external_contact import (
    AddContactWayBody,
    AddContactWayResponse,
    AddCorpTagBody,
    AddCorpTagResponse,
    AddFollowRuleBody,
    AddFollowRuleResponse,
    AddInterceptRuleBody,
    AddInterceptRuleResponse,
    AddMomentTaskBody,
    AddMomentTaskResponse,
    AddMsgTemplateBody,
    AddMsgTemplateResponse,
    AddPendingSubsciberBody,
    AddPendingSubsciberResponse,
    AddProductAlbumBody,
    AddProductAlbumResponse,
    AddStrategyTagBody,
    AddStrategyTagResponse,
    BatchToExternalUserIdBody,
    BatchToExternalUserIdResponse,
    CancelGroupMsgSendBody,
    CancelMomentTaskBody,
    CheckFollowUserBody,
    CheckFollowUserResponse,
    CloseTempChatBody,
    ContactListBody,
    ContactListResponse,
    ConvertToOpenIdBody,
    CustomerAcquisitionQuotaResponse,
    DelContactWayBody,
    DelCorpTagBody,
    DeleteProductAlbumBody,
    DelFollowRuleBody,
    DelInterceptRuleBody,
    DelPendingSubsciberBody,
    DelStrategyTagBody,
    EditCorpTagBody,
    EditFollowRuleBody,
    EditStrategyTagBody,
    EditSubscriberBody,
    FromServiceExternalUserIdBody,
    FromServiceExternalUserIdResponse,
    GetContactWayBody,
    GetContactWayResponse,
    GetCorpTagListBody,
    GetCorpTagListResponse,
    GetFollowUserListResponse,
    GetGroupMsgListV2Body,
    GetGroupMsgListV2Response,
    GetGroupMsgSendResultBody,
    GetGroupMsgSendResultResponse,
    GetGroupMsgTaskBody,
    GetGroupMsgTaskResponse,
    GetInterceptRuleBody,
    GetInterceptRuleListResponse,
    GetInterceptRuleResponse,
    GetMomentCommentsBody,
    GetMomentCommentsResponse,
    GetMomentCustomerListBody,
    GetMomentCustomerListResponse,
    GetMomentListBody,
    GetMomentListResponse,
    GetMomentSendResultBody,
    GetMomentSendResultResponse,
    GetMomentTaskBody,
    GetMomentTaskResponse,
    GetMomentTaskResultResponse,
    GetNewExternalUserIdBody,
    GetNewExternalUserIdResponse,
    GetPendingSubsciberBody,
    GetPendingSubsciberResponse,
    GetProductAlbumBody,
    GetProductAlbumListBody,
    GetProductAlbumListResponse,
    GetProductAlbumResponse,
    GetResponse,
    GetStrategyTagListBody,
    GetStrategyTagListResponse,
    GetSubscribeModeResponse,
    GetSubscribeQrCodeResponse,
    GetUnassignedListBody,
    GetUnassignedListResponse,
    GetUserBehaviorDataBody,
    GetUserBehaviorDataResponse,
    ListContactWayBody,
    ListContactWayResponse,
    ListFollowRuleResponse,
    ListPendingSubsciberBody,
    ListPendingSubsciberResponse,
    ListResponse,
    ListSubscriberBody,
    ListSubscriberResponse,
    MarkTagBody,
    OpenGidToChatIdBody,
    RemarkBody,
    RemindGroupMsgSendBody,
    RemoveSubscriberBody,
    SendWelcomeMsgBody,
    SetSubscribeModeBody,
    ToServiceExternalUserIdBody,
    TransferBody,
    TransferCustomerBody,
    TransferCustomerResponse,
    TransferResultBody,
    TransferResultResponse,
    UpdateContactWayBody,
    UpdateInterceptRuleBody,
    UpdatePendingSubsciberBody,
    UpdateProductAlbumBody,
)
from ...models.query import ExternalContactParams, JobIdParams, UserIdParams
from .. import WorkAPI


class ExternalContactAPI(WorkAPI):
    """企业微信 external_contact.external_contact 资源."""

    def add_contact_way(
        self, **fields: Unpack[AddContactWayBody]
    ) -> AddContactWayResponse:
        """接口英文名：add_contact_way.

        该接口用于配置客户联系「联系我」方式。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: AddContactWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 type、scene。

        Returns:
            AddContactWayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_contact_way",
            json=self._checked_body(AddContactWayBody, fields),
            result_processor=response_parser(AddContactWayResponse),
        )

    def add_corp_tag(self, **fields: Unpack[AddCorpTagBody]) -> AddCorpTagResponse:
        """接口英文名：add_corp_tag.

        该接口用于添加企业客户或班级标签。

        https://developer.work.weixin.qq.com/document/path/92305

        Args:
            **fields: AddCorpTagBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            AddCorpTagResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_corp_tag",
            json=wire_body(AddCorpTagBody, fields),
            result_processor=response_parser(AddCorpTagResponse),
        )

    def add_follow_rule(
        self, **fields: Unpack[AddFollowRuleBody]
    ) -> AddFollowRuleResponse:
        """接口英文名：add_follow_rule.

        该接口用于添加规则配置。

        https://developer.work.weixin.qq.com/document/path/92289

        Args:
            **fields: AddFollowRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_subscriber_range、user_range。

        Returns:
            AddFollowRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_follow_rule",
            json=self._checked_body(AddFollowRuleBody, fields),
            result_processor=response_parser(AddFollowRuleResponse),
        )

    def add_intercept_rule(
        self, **fields: Unpack[AddInterceptRuleBody]
    ) -> AddInterceptRuleResponse:
        """接口英文名：add_intercept_rule.

        该接口用于新建敏感词规则。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: AddInterceptRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 rule_name、word_list、intercept_type、applicable_range。

        Returns:
            AddInterceptRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_intercept_rule",
            json=self._checked_body(AddInterceptRuleBody, fields),
            result_processor=response_parser(AddInterceptRuleResponse),
        )

    def add_moment_task(
        self, **fields: Unpack[AddMomentTaskBody]
    ) -> AddMomentTaskResponse:
        """接口英文名：add_moment_task.

        该接口用于创建发表任务。

        text 和 attachments 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/95094

        Args:
            **fields: AddMomentTaskBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            AddMomentTaskResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_moment_task",
            json=self._checked_body(
                AddMomentTaskBody, fields, any_of=("text", "attachments")
            ),
            result_processor=response_parser(AddMomentTaskResponse),
        )

    def add_msg_template(
        self, **fields: Unpack[AddMsgTemplateBody]
    ) -> AddMsgTemplateResponse:
        """接口英文名：add_msg_template.

        该接口用于创建企业群发。

        text 和 attachments 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/92135

        Args:
            **fields: AddMsgTemplateBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            AddMsgTemplateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_msg_template",
            json=self._checked_body(
                AddMsgTemplateBody, fields, any_of=("text", "attachments")
            ),
            result_processor=response_parser(AddMsgTemplateResponse),
        )

    def add_pending_subsciber(
        self, **fields: Unpack[AddPendingSubsciberBody]
    ) -> AddPendingSubsciberResponse:
        """接口英文名：add_pending_subsciber.

        该接口用于批量导入家长。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: AddPendingSubsciberBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 pending_info。

        Returns:
            AddPendingSubsciberResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_pending_subsciber",
            json=self._checked_body(AddPendingSubsciberBody, fields),
            result_processor=response_parser(AddPendingSubsciberResponse),
        )

    def add_product_album(
        self, **fields: Unpack[AddProductAlbumBody]
    ) -> AddProductAlbumResponse:
        """接口英文名：add_product_album.

        该接口用于创建商品图册。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: AddProductAlbumBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 description、price、attachments。

        Returns:
            AddProductAlbumResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_product_album",
            json=self._checked_body(AddProductAlbumBody, fields),
            result_processor=response_parser(AddProductAlbumResponse),
        )

    def add_strategy_tag(
        self, **fields: Unpack[AddStrategyTagBody]
    ) -> AddStrategyTagResponse:
        """接口英文名：add_strategy_tag.

        该接口用于为指定规则组创建企业客户标签。

        https://developer.work.weixin.qq.com/document/path/94882

        Args:
            **fields: AddStrategyTagBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 strategy_id。

        Returns:
            AddStrategyTagResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_strategy_tag",
            json=self._checked_body(AddStrategyTagBody, fields),
            result_processor=response_parser(AddStrategyTagResponse),
        )

    def batch_to_external_user_id(
        self, **fields: Unpack[BatchToExternalUserIdBody]
    ) -> BatchToExternalUserIdResponse:
        """接口英文名：batch_to_external_userid.

        该接口用于手机号转外部联系人ID。

        https://developer.work.weixin.qq.com/document/path/92506

        Args:
            **fields: BatchToExternalUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mobiles。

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

    def cancel_group_msg_send(
        self, **fields: Unpack[CancelGroupMsgSendBody]
    ) -> StatusResponse:
        """接口英文名：cancel_groupmsg_send.

        该接口用于停止企业群发。

        https://developer.work.weixin.qq.com/document/path/97611

        Args:
            **fields: CancelGroupMsgSendBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 msg_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/cancel_groupmsg_send",
            json=self._checked_body(CancelGroupMsgSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def cancel_moment_task(
        self, **fields: Unpack[CancelMomentTaskBody]
    ) -> StatusResponse:
        """接口英文名：cancel_moment_task.

        该接口用于停止发表企业朋友圈。

        https://developer.work.weixin.qq.com/document/path/97612

        Args:
            **fields: CancelMomentTaskBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 moment_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/cancel_moment_task",
            json=self._checked_body(CancelMomentTaskBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def check_follow_user(
        self, **fields: Unpack[CheckFollowUserBody]
    ) -> CheckFollowUserResponse:
        """接口英文名：check_follow_user.

        该接口用于检查用户是否配置了客户联系功能使用权限。

        https://developer.work.weixin.qq.com/document/path/96312

        Args:
            **fields: CheckFollowUserBody 中的业务字段，嵌套对象使用协议字段名。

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

    def close_temp_chat(self, **fields: Unpack[CloseTempChatBody]) -> StatusResponse:
        """接口英文名：close_temp_chat.

        该接口用于结束临时会话。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: CloseTempChatBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、external_user_id。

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

    def contact_list(self, **fields: Unpack[ContactListBody]) -> ContactListResponse:
        """接口英文名：contact_list.

        该接口用于获取已服务的外部联系人。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99434

        Args:
            **fields: ContactListBody 中的业务字段，嵌套对象使用协议字段名。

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
    ) -> StatusResponse:
        """接口英文名：convert_to_openid.

        该接口用于外部联系人openid转换。

        https://developer.work.weixin.qq.com/document/path/92323

        Args:
            **fields: ConvertToOpenIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/convert_to_openid",
            json=self._checked_body(ConvertToOpenIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def customer_acquisition_quota(self) -> CustomerAcquisitionQuotaResponse:
        """接口英文名：customer_acquisition_quota.

        该接口用于查询剩余使用量。

        https://developer.work.weixin.qq.com/document/path/97375

        Returns:
            CustomerAcquisitionQuotaResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/customer_acquisition_quota",
            result_processor=response_parser(CustomerAcquisitionQuotaResponse),
        )

    def del_contact_way(self, **fields: Unpack[DelContactWayBody]) -> StatusResponse:
        """接口英文名：del_contact_way.

        该接口用于删除企业已配置的「联系我」方式。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: DelContactWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 config_id。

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

    def del_corp_tag(self, **fields: Unpack[DelCorpTagBody]) -> StatusResponse:
        """接口英文名：del_corp_tag.

        该接口用于删除企业客户或班级标签。

        tag_id 和 group_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/92305

        Args:
            **fields: DelCorpTagBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_corp_tag",
            json=self._checked_body(
                DelCorpTagBody, fields, any_of=("tag_id", "group_id")
            ),
            result_processor=response_parser(StatusResponse),
        )

    def del_follow_rule(self, **fields: Unpack[DelFollowRuleBody]) -> StatusResponse:
        """接口英文名：del_follow_rule.

        该接口用于删除规则配置。

        https://developer.work.weixin.qq.com/document/path/92289

        Args:
            **fields: DelFollowRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 rule_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_follow_rule",
            json=self._checked_body(DelFollowRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def del_intercept_rule(
        self, **fields: Unpack[DelInterceptRuleBody]
    ) -> StatusResponse:
        """接口英文名：del_intercept_rule.

        该接口用于删除敏感词规则。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: DelInterceptRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 rule_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_intercept_rule",
            json=self._checked_body(DelInterceptRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def del_pending_subsciber(
        self, **fields: Unpack[DelPendingSubsciberBody]
    ) -> StatusResponse:
        """接口英文名：del_pending_subsciber.

        该接口用于批量删除家长。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: DelPendingSubsciberBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_pending_subsciber",
            json=self._checked_body(DelPendingSubsciberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def del_strategy_tag(self, **fields: Unpack[DelStrategyTagBody]) -> StatusResponse:
        """接口英文名：del_strategy_tag.

        该接口用于删除指定规则组下的企业客户标签。

        tag_id 和 group_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/94882

        Args:
            **fields: DelStrategyTagBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_strategy_tag",
            json=self._checked_body(
                DelStrategyTagBody, fields, any_of=("tag_id", "group_id")
            ),
            result_processor=response_parser(StatusResponse),
        )

    def delete_product_album(
        self, **fields: Unpack[DeleteProductAlbumBody]
    ) -> StatusResponse:
        """接口英文名：delete_product_album.

        该接口用于删除商品图册。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: DeleteProductAlbumBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 product_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/delete_product_album",
            json=self._checked_body(DeleteProductAlbumBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit_corp_tag(self, **fields: Unpack[EditCorpTagBody]) -> StatusResponse:
        """接口英文名：edit_corp_tag.

        该接口用于编辑企业客户或班级标签。

        https://developer.work.weixin.qq.com/document/path/92305

        Args:
            **fields: EditCorpTagBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/edit_corp_tag",
            json=self._checked_body(EditCorpTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit_follow_rule(self, **fields: Unpack[EditFollowRuleBody]) -> StatusResponse:
        """接口英文名：edit_follow_rule.

        该接口用于编辑规则配置。

        https://developer.work.weixin.qq.com/document/path/92289

        Args:
            **fields: EditFollowRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 rule_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/edit_follow_rule",
            json=self._checked_body(EditFollowRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit_strategy_tag(
        self, **fields: Unpack[EditStrategyTagBody]
    ) -> StatusResponse:
        """接口英文名：edit_strategy_tag.

        该接口用于编辑指定规则组下的企业客户标签。

        https://developer.work.weixin.qq.com/document/path/94882

        Args:
            **fields: EditStrategyTagBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/edit_strategy_tag",
            json=self._checked_body(EditStrategyTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit_subscriber(self, **fields: Unpack[EditSubscriberBody]) -> StatusResponse:
        """接口英文名：edit_subscriber.

        该接口用于编辑已关注「学校通知」的家长。

        https://developer.work.weixin.qq.com/document/path/92308

        Args:
            **fields: EditSubscriberBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/edit_subscriber",
            json=self._checked_body(EditSubscriberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def from_service_external_user_id(
        self, **fields: Unpack[FromServiceExternalUserIdBody]
    ) -> FromServiceExternalUserIdResponse:
        """接口英文名：from_service_external_userid.

        该接口用于external_userid转换。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/95884

        Args:
            **fields: FromServiceExternalUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id、source_agent_id。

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
            params=ExternalContactParams(
                external_user_id=external_user_id, cursor=cursor
            ).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_contact_way(
        self, **fields: Unpack[GetContactWayBody]
    ) -> GetContactWayResponse:
        """接口英文名：get_contact_way.

        该接口用于获取企业已配置的「联系我」方式。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: GetContactWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 config_id。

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

    def get_corp_tag_list(
        self, **fields: Unpack[GetCorpTagListBody]
    ) -> GetCorpTagListResponse:
        """接口英文名：get_corp_tag_list.

        该接口用于获取企业客户或班级标签库。

        https://developer.work.weixin.qq.com/document/path/92305

        Args:
            **fields: GetCorpTagListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetCorpTagListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_corp_tag_list",
            json=wire_body(GetCorpTagListBody, fields),
            result_processor=response_parser(GetCorpTagListResponse),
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
            result_processor=response_parser(GetFollowUserListResponse),
        )

    def get_group_msg_list_v2(
        self, **fields: Unpack[GetGroupMsgListV2Body]
    ) -> GetGroupMsgListV2Response:
        """接口英文名：get_groupmsg_list_v2.

        该接口用于获取群发记录列表。

        https://developer.work.weixin.qq.com/document/path/93338

        Args:
            **fields: GetGroupMsgListV2Body 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            GetGroupMsgListV2Response 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_list_v2",
            json=self._checked_body(GetGroupMsgListV2Body, fields),
            result_processor=response_parser(GetGroupMsgListV2Response),
        )

    def get_group_msg_send_result(
        self, **fields: Unpack[GetGroupMsgSendResultBody]
    ) -> GetGroupMsgSendResultResponse:
        """接口英文名：get_groupmsg_send_result.

        该接口用于获取企业群发成员执行结果。

        https://developer.work.weixin.qq.com/document/path/93338

        Args:
            **fields: GetGroupMsgSendResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 msg_id、user_id。

        Returns:
            GetGroupMsgSendResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_send_result",
            json=self._checked_body(GetGroupMsgSendResultBody, fields),
            result_processor=response_parser(GetGroupMsgSendResultResponse),
        )

    def get_group_msg_task(
        self, **fields: Unpack[GetGroupMsgTaskBody]
    ) -> GetGroupMsgTaskResponse:
        """接口英文名：get_groupmsg_task.

        该接口用于获取群发成员发送任务列表。

        https://developer.work.weixin.qq.com/document/path/93338

        Args:
            **fields: GetGroupMsgTaskBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 msg_id。

        Returns:
            GetGroupMsgTaskResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_task",
            json=self._checked_body(GetGroupMsgTaskBody, fields),
            result_processor=response_parser(GetGroupMsgTaskResponse),
        )

    def get_intercept_rule(
        self, **fields: Unpack[GetInterceptRuleBody]
    ) -> GetInterceptRuleResponse:
        """接口英文名：get_intercept_rule.

        该接口用于获取敏感词规则详情。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: GetInterceptRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 rule_id。

        Returns:
            GetInterceptRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_intercept_rule",
            json=self._checked_body(GetInterceptRuleBody, fields),
            result_processor=response_parser(GetInterceptRuleResponse),
        )

    def get_intercept_rule_list(self) -> GetInterceptRuleListResponse:
        """接口英文名：get_intercept_rule_list.

        该接口用于获取敏感词规则列表。

        https://developer.work.weixin.qq.com/document/path/95097

        Returns:
            GetInterceptRuleListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_intercept_rule_list",
            result_processor=response_parser(GetInterceptRuleListResponse),
        )

    def get_moment_comments(
        self, **fields: Unpack[GetMomentCommentsBody]
    ) -> GetMomentCommentsResponse:
        """接口英文名：get_moment_comments.

        该接口用于获取客户朋友圈的互动数据。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentCommentsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 moment_id、user_id。

        Returns:
            GetMomentCommentsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_comments",
            json=self._checked_body(GetMomentCommentsBody, fields),
            result_processor=response_parser(GetMomentCommentsResponse),
        )

    def get_moment_customer_list(
        self, **fields: Unpack[GetMomentCustomerListBody]
    ) -> GetMomentCustomerListResponse:
        """接口英文名：get_moment_customer_list.

        该接口用于获取客户朋友圈发表时选择的可见范围。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentCustomerListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 moment_id、user_id。

        Returns:
            GetMomentCustomerListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_customer_list",
            json=self._checked_body(GetMomentCustomerListBody, fields),
            result_processor=response_parser(GetMomentCustomerListResponse),
        )

    def get_moment_list(
        self, **fields: Unpack[GetMomentListBody]
    ) -> GetMomentListResponse:
        """接口英文名：get_moment_list.

        该接口用于获取企业全部的发表列表。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            GetMomentListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_list",
            json=self._checked_body(GetMomentListBody, fields),
            result_processor=response_parser(GetMomentListResponse),
        )

    def get_moment_send_result(
        self, **fields: Unpack[GetMomentSendResultBody]
    ) -> GetMomentSendResultResponse:
        """接口英文名：get_moment_send_result.

        该接口用于获取客户朋友圈发表后的可见客户列表。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentSendResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 moment_id、user_id。

        Returns:
            GetMomentSendResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_send_result",
            json=self._checked_body(GetMomentSendResultBody, fields),
            result_processor=response_parser(GetMomentSendResultResponse),
        )

    def get_moment_task(
        self, **fields: Unpack[GetMomentTaskBody]
    ) -> GetMomentTaskResponse:
        """接口英文名：get_moment_task.

        该接口用于获取客户朋友圈企业发表的列表。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentTaskBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 moment_id。

        Returns:
            GetMomentTaskResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_task",
            json=self._checked_body(GetMomentTaskBody, fields),
            result_processor=response_parser(GetMomentTaskResponse),
        )

    @renamed_keywords(jobid="job_id")
    def get_moment_task_result(self, *, job_id: str) -> GetMomentTaskResultResponse:
        """接口英文名：get_moment_task_result.

        该接口用于获取任务创建结果。

        https://developer.work.weixin.qq.com/document/path/95094

        Args:
            job_id: 提交任务时接口返回的任务 ID。

        Returns:
            GetMomentTaskResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_moment_task_result",
            params=JobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetMomentTaskResultResponse),
        )

    def get_new_external_user_id(
        self, **fields: Unpack[GetNewExternalUserIdBody]
    ) -> GetNewExternalUserIdResponse:
        """接口英文名：get_new_external_userid.

        该接口用于转换external_userid。

        自建应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: GetNewExternalUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id_list。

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

    def get_pending_subsciber(
        self, **fields: Unpack[GetPendingSubsciberBody]
    ) -> GetPendingSubsciberResponse:
        """接口英文名：get_pending_subsciber.

        该接口用于获取家长信息。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: GetPendingSubsciberBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 foreign_key。

        Returns:
            GetPendingSubsciberResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_pending_subsciber",
            json=self._checked_body(GetPendingSubsciberBody, fields),
            result_processor=response_parser(GetPendingSubsciberResponse),
        )

    def get_product_album(
        self, **fields: Unpack[GetProductAlbumBody]
    ) -> GetProductAlbumResponse:
        """接口英文名：get_product_album.

        该接口用于获取商品图册。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: GetProductAlbumBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 product_id。

        Returns:
            GetProductAlbumResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_product_album",
            json=self._checked_body(GetProductAlbumBody, fields),
            result_processor=response_parser(GetProductAlbumResponse),
        )

    def get_product_album_list(
        self, **fields: Unpack[GetProductAlbumListBody]
    ) -> GetProductAlbumListResponse:
        """接口英文名：get_product_album_list.

        该接口用于获取商品图册列表。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: GetProductAlbumListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetProductAlbumListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_product_album_list",
            json=wire_body(GetProductAlbumListBody, fields),
            result_processor=response_parser(GetProductAlbumListResponse),
        )

    def get_strategy_tag_list(
        self, **fields: Unpack[GetStrategyTagListBody]
    ) -> GetStrategyTagListResponse:
        """接口英文名：get_strategy_tag_list.

        该接口用于获取指定规则组下的企业客户标签。

        https://developer.work.weixin.qq.com/document/path/94882

        Args:
            **fields: GetStrategyTagListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetStrategyTagListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_strategy_tag_list",
            json=wire_body(GetStrategyTagListBody, fields),
            result_processor=response_parser(GetStrategyTagListResponse),
        )

    def get_subscribe_mode(self) -> GetSubscribeModeResponse:
        """接口英文名：get_subscribe_mode.

        该接口用于获取关注「学校通知」的模式。

        https://developer.work.weixin.qq.com/document/path/92318

        Returns:
            GetSubscribeModeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_subscribe_mode",
            result_processor=response_parser(GetSubscribeModeResponse),
        )

    def get_subscribe_qr_code(self) -> GetSubscribeQrCodeResponse:
        """接口英文名：get_subscribe_qr_code.

        该接口用于获取「学校通知」二维码。

        https://developer.work.weixin.qq.com/document/path/92320

        Returns:
            GetSubscribeQrCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_subscribe_qr_code",
            result_processor=response_parser(GetSubscribeQrCodeResponse),
        )

    def get_unassigned_list(
        self, **fields: Unpack[GetUnassignedListBody]
    ) -> GetUnassignedListResponse:
        """接口英文名：get_unassigned_list.

        该接口用于获取待分配的离职成员列表。

        https://developer.work.weixin.qq.com/document/path/92124

        Args:
            **fields: GetUnassignedListBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: GetUserBehaviorDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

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
            params=UserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    def list_contact_way(
        self, **fields: Unpack[ListContactWayBody]
    ) -> ListContactWayResponse:
        """接口英文名：list_contact_way.

        该接口用于获取企业已配置的「联系我」列表。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: ListContactWayBody 中的业务字段，嵌套对象使用协议字段名。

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

    def list_follow_rule(self) -> ListFollowRuleResponse:
        """接口英文名：list_follow_rule.

        该接口用于获取家长可添加老师的规则配置。

        https://developer.work.weixin.qq.com/document/path/92289

        Returns:
            ListFollowRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/list_follow_rule",
            result_processor=response_parser(ListFollowRuleResponse),
        )

    def list_pending_subsciber(
        self, **fields: Unpack[ListPendingSubsciberBody]
    ) -> ListPendingSubsciberResponse:
        """接口英文名：list_pending_subsciber.

        该接口用于获取家长列表。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: ListPendingSubsciberBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 offset、limit。

        Returns:
            ListPendingSubsciberResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/list_pending_subsciber",
            json=self._checked_body(ListPendingSubsciberBody, fields),
            result_processor=response_parser(ListPendingSubsciberResponse),
        )

    def list_subscriber(
        self, **fields: Unpack[ListSubscriberBody]
    ) -> ListSubscriberResponse:
        """接口英文名：list_subscriber.

        该接口用于获取已关注「学校通知」的家长列表。

        https://developer.work.weixin.qq.com/document/path/92288

        Args:
            **fields: ListSubscriberBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListSubscriberResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/list_subscriber",
            json=wire_body(ListSubscriberBody, fields),
            result_processor=response_parser(ListSubscriberResponse),
        )

    def mark_tag(self, **fields: Unpack[MarkTagBody]) -> StatusResponse:
        """接口英文名：mark_tag.

        该接口用于编辑客户企业标签。

        https://developer.work.weixin.qq.com/document/path/92118

        Args:
            **fields: MarkTagBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、external_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/mark_tag",
            json=self._checked_body(MarkTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def open_gid_to_chat_id(
        self, **fields: Unpack[OpenGidToChatIdBody]
    ) -> StatusResponse:
        """接口英文名：opengid_to_chatid.

        该接口用于客户群opengid转换。

        https://developer.work.weixin.qq.com/document/path/94822

        Args:
            **fields: OpenGidToChatIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_gid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/opengid_to_chatid",
            json=self._checked_body(OpenGidToChatIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def remark(self, **fields: Unpack[RemarkBody]) -> StatusResponse:
        """接口英文名：remark.

        该接口用于修改客户备注信息。

        https://developer.work.weixin.qq.com/document/path/92115

        Args:
            **fields: RemarkBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、external_user_id。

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

    def remind_group_msg_send(
        self, **fields: Unpack[RemindGroupMsgSendBody]
    ) -> StatusResponse:
        """接口英文名：remind_groupmsg_send.

        该接口用于提醒成员群发。

        https://developer.work.weixin.qq.com/document/path/97610

        Args:
            **fields: RemindGroupMsgSendBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 msg_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/remind_groupmsg_send",
            json=self._checked_body(RemindGroupMsgSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def remove_subscriber(
        self, **fields: Unpack[RemoveSubscriberBody]
    ) -> StatusResponse:
        """接口英文名：remove_subscriber.

        该接口用于移除已关注「学校通知」的家长。

        https://developer.work.weixin.qq.com/document/path/92309

        Args:
            **fields: RemoveSubscriberBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/remove_subscriber",
            json=self._checked_body(RemoveSubscriberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def send_welcome_msg(self, **fields: Unpack[SendWelcomeMsgBody]) -> StatusResponse:
        """接口英文名：send_welcome_msg.

        该接口用于发送新客户欢迎语。

        https://developer.work.weixin.qq.com/document/path/92137

        Args:
            **fields: SendWelcomeMsgBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 welcome_code。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/send_welcome_msg",
            json=self._checked_body(SendWelcomeMsgBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_subscribe_mode(
        self, **fields: Unpack[SetSubscribeModeBody]
    ) -> StatusResponse:
        """接口英文名：set_subscribe_mode.

        该接口用于设置关注「学校通知」的模式。

        https://developer.work.weixin.qq.com/document/path/92318

        Args:
            **fields: SetSubscribeModeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 subscribe_mode。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/set_subscribe_mode",
            json=self._checked_body(SetSubscribeModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def to_service_external_user_id(
        self, **fields: Unpack[ToServiceExternalUserIdBody]
    ) -> StatusResponse:
        """接口英文名：to_service_external_userid.

        该接口用于代开发应用external_userid转换。

        https://developer.work.weixin.qq.com/document/path/95195

        Args:
            **fields: ToServiceExternalUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/to_service_external_userid",
            json=self._checked_body(ToServiceExternalUserIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def transfer(self, **fields: Unpack[TransferBody]) -> StatusResponse:
        """接口英文名：transfer.

        该接口用于离职成员的外部联系人再分配。

        https://developer.work.weixin.qq.com/document/path/92304

        Args:
            **fields: TransferBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id、handover_user_id、takeover_user_id。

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
            **fields: TransferCustomerBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 handover_user_id、takeover_user_id、external_user_id。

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

    def transfer_result(
        self, **fields: Unpack[TransferResultBody]
    ) -> TransferResultResponse:
        """接口英文名：transfer_result.

        该接口用于查询客户接替状态。

        https://developer.work.weixin.qq.com/document/path/94088

        Args:
            **fields: TransferResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 handover_user_id、takeover_user_id。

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

    def update_contact_way(
        self, **fields: Unpack[UpdateContactWayBody]
    ) -> StatusResponse:
        """接口英文名：update_contact_way.

        该接口用于更新企业已配置的「联系我」方式。

        https://developer.work.weixin.qq.com/document/path/92228

        Args:
            **fields: UpdateContactWayBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 config_id。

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

    def update_intercept_rule(
        self, **fields: Unpack[UpdateInterceptRuleBody]
    ) -> StatusResponse:
        """接口英文名：update_intercept_rule.

        该接口用于修改敏感词规则。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: UpdateInterceptRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 rule_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/update_intercept_rule",
            json=self._checked_body(UpdateInterceptRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_pending_subsciber(
        self, **fields: Unpack[UpdatePendingSubsciberBody]
    ) -> StatusResponse:
        """接口英文名：update_pending_subsciber.

        该接口用于修改家长信息。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: UpdatePendingSubsciberBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 student_name、tag_id、mobile、relation。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/update_pending_subsciber",
            json=self._checked_body(UpdatePendingSubsciberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_product_album(
        self, **fields: Unpack[UpdateProductAlbumBody]
    ) -> StatusResponse:
        """接口英文名：update_product_album.

        该接口用于编辑商品图册。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: UpdateProductAlbumBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 product_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/update_product_album",
            json=self._checked_body(UpdateProductAlbumBody, fields),
            result_processor=response_parser(StatusResponse),
        )
