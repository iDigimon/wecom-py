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
    ConvertToOpenIdResponse,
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
    OpenGidToChatIdResponse,
    RemarkBody,
    RemindGroupMsgSendBody,
    RemoveSubscriberBody,
    SendWelcomeMsgBody,
    SetSubscribeModeBody,
    ToServiceExternalUserIdBody,
    ToServiceExternalUserIdResponse,
    TransferBody,
    TransferCustomerBody,
    TransferCustomerResponse,
    TransferResultBody,
    TransferResultResponse,
    UpdateContactWayBody,
    UpdateInterceptRuleBody,
    UpdatePendingSubsciberBody,
    UpdateProductAlbumBody,
    _check_contact_way,
    _check_intercept_range,
)
from ...models.query import (
    BoundedJobIdParams,
    ExternalContactParams,
    UserIdParams,
)
from .. import WorkAPI


class ExternalContactAPI(WorkAPI):
    """企业微信 external_contact.external_contact 资源."""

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

    def add_corp_tag(self, **fields: Unpack[AddCorpTagBody]) -> AddCorpTagResponse:
        """接口英文名：add_corp_tag.

        该接口用于添加企业客户或班级标签。

        https://developer.work.weixin.qq.com/document/path/92305

        Args:
            **fields: AddCorpTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                group_id: 标签组id。
                group_name: 标签组名称，最长为30个字符。
                order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                tag: 客户标签信息。每项须含 name。
                agent_id: 企业应用标识，协议字段 agentid。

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
            **fields: AddFollowRuleBody 定义的关键字参数。
                external_subscriber_range: 必填。适用规则的家长范围对象，按协议原名填写。
                user_range: 必填。允许家长添加好友的教师范围对象，按协议原名填写。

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

        applicable_range 须包含成员或部门。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: AddInterceptRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                rule_name: 必填。规则名称，长度1~20个utf8字符。
                word_list: 必填。敏感词列表，敏感词长度1~32个utf8字符，列表大小不能超过300个。
                intercept_type: 必填。拦截方式，1:警告并拦截发送；2:仅发警告。
                applicable_range: 必填。需要执行拦截规则的成员和部门。可传 user_list、department_list。
                semantics_list: 额外的拦截语义规则，1：手机号、2：邮箱地址、3：红包。

        Returns:
            AddInterceptRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_intercept_rule",
            json=self._checked_body(
                AddInterceptRuleBody,
                fields,
                check=_check_intercept_range,
            ),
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
            **fields: AddMomentTaskBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                text: 朋友圈正文，与 attachments 至少提供一项。须含 content。
                attachments: 与 text 至少提供一项。可选择最多 9 张图片、1 个视频或 1 个链接，类型不能混用。
                    每项可传 msgtype、image、link 等。
                visible_range: 指定的发表范围；若未指定，则表示执行者为应用可见范围内所有成员。
                    可传 sender_list、external_contact_list。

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

        text 和 attachments 至少提供一项。chat_type 为 group 时须提供 sender。

        https://developer.work.weixin.qq.com/document/path/92135

        Args:
            **fields: AddMsgTemplateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chat_type: 群发任务的类型，默认为single，表示发送给客户，group表示发送给客户群。
                external_user_id: 客户的externaluserid列表，仅在chat_type为single时有效，
                    最多可一次指定1万个客户，协议字段 external_userid。
                chat_id_list: 客户群id列表，仅在chat_type为group时有效，最多可一次指定2000个客户群。
                    指定群id之后，收到任务的群主无须再选择客户群，仅对4.1.10及以上版本的企业微信终端生效。
                tag_filter: 接收客户的标签筛选条件。可传 group_list。
                sender: 发送企业群发消息的成员userid，当类型为发送给客户群时必填。
                allow_select: 是否允许成员在待发送客户列表中重新进行选择，默认为false，仅支持客户群发场景。
                text: 群发正文，与 attachments 至少提供一项。须含 content。
                attachments: 群发附件，最多 9 个，与 text 至少提供一项。每项可传 msgtype、image、link 等。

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
                AddMsgTemplateBody,
                fields,
                any_of=("text", "attachments"),
                required=("sender",) if fields.get("chat_type") == "group" else (),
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
            **fields: AddPendingSubsciberBody 定义的关键字参数。
                pending_info: 必填。每项为一名待导入家长的资料对象，按协议原名填写，每次最多 1000 项。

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
            **fields: AddProductAlbumBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                description: 必填。商品的名称、特色等;不超过300个字。
                price: 必填。商品的价格，单位为分；最大不超过5万元。
                attachments: 必填。附件类型，仅支持image，最多不超过9个附件。每项可传 type、image。
                product_sn: 商品编码；不超过128个字节；只能输入数字和字母。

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
            **fields: AddStrategyTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                strategy_id: 必填。规则组id。
                group_id: 要查询的标签组id，返回该标签组以及其下的所有标签信息。
                group_name: 标签组名称，最长为30个字符。
                order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                tag: 客户标签信息。每项须含 name。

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

    def cancel_group_msg_send(
        self, **fields: Unpack[CancelGroupMsgSendBody]
    ) -> StatusResponse:
        """接口英文名：cancel_groupmsg_send.

        该接口用于停止企业群发。

        https://developer.work.weixin.qq.com/document/path/97611

        Args:
            **fields: CancelGroupMsgSendBody 定义的关键字参数。
                msg_id: 必填。群发消息的id，通过接口返回，协议字段 msgid。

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
            **fields: CancelMomentTaskBody 定义的关键字参数。
                moment_id: 必填。朋友圈id，可通过接口获取朋友圈企业发表的列表。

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

    def del_corp_tag(self, **fields: Unpack[DelCorpTagBody]) -> StatusResponse:
        """接口英文名：del_corp_tag.

        该接口用于删除企业客户或班级标签。

        tag_id 和 group_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/92305

        Args:
            **fields: DelCorpTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 要查询的标签id，如果不填则获取该学校的所有班级标签，目前暂不支持标签组id。
                group_id: 标签组id。
                agent_id: 企业应用标识，协议字段 agentid。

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
            **fields: DelFollowRuleBody 定义的关键字参数。
                rule_id: 必填。规则id，从1开始自增。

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
            **fields: DelInterceptRuleBody 定义的关键字参数。
                rule_id: 必填。规则id。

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
            **fields: DelPendingSubsciberBody 定义的关键字参数。
                pending_info: 必填。需要导入的信息，最多支持一次导入1000条。每项须含 student_name、mobile。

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
            **fields: DelStrategyTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 要查询的标签id。
                group_id: 要查询的标签组id，返回该标签组以及其下的所有标签信息。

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
            **fields: DeleteProductAlbumBody 定义的关键字参数。
                product_id: 必填。商品id。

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
            **fields: EditCorpTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                id: 必填。标签或标签组的id列表。
                name: 新的标签或标签组名称，最长为30个字符。
                order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                agent_id: 企业应用标识，协议字段 agentid。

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
            **fields: EditFollowRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                rule_id: 必填。规则id，从1开始自增。
                external_subscriber_range: 适用规则的家长范围对象，按协议原名填写。
                user_range: 允许家长添加好友的教师范围对象，按协议原名填写。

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
            **fields: EditStrategyTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                id: 必填。标签或标签组的id。
                name: 新的标签或标签组名称，最长为30个字符。
                order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。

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
            **fields: EditSubscriberBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                external_user_id: 必填。外部联系人userid，协议字段 external_userid。
                tag_id: 默认标签id。
                remark: 外部联系人的默认备注信息，最长为20个字符。
                remark_mobiles: 外部联系人的默认备注手机号。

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

    def get_corp_tag_list(
        self, **fields: Unpack[GetCorpTagListBody]
    ) -> GetCorpTagListResponse:
        """接口英文名：get_corp_tag_list.

        该接口用于获取企业客户或班级标签库。

        https://developer.work.weixin.qq.com/document/path/92305

        Args:
            **fields: GetCorpTagListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 要查询的标签id，如果不填则获取该学校的所有班级标签，目前暂不支持标签组id。
                group_id: 标签组id。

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

        查询跨度不能超过一个月（按 31 天上限校验）。

        https://developer.work.weixin.qq.com/document/path/93338

        Args:
            **fields: GetGroupMsgListV2Body 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chat_type: 必填。群发任务的类型，默认为single，表示发送给客户，group表示发送给客户群。
                start_time: 必填。群发任务记录开始时间。
                end_time: 必填。群发任务记录结束时间。
                creator: 群发任务创建人企业账号id。
                filter_type: 创建人类型。0：企业发表 1：个人发表 2：所有，包括个人创建以及企业创建，默认情况下为所有类型。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

        Returns:
            GetGroupMsgListV2Response 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_list_v2",
            json=self._checked_body(
                GetGroupMsgListV2Body,
                fields,
                max_days=31,
            ),
            result_processor=response_parser(GetGroupMsgListV2Response),
        )

    def get_group_msg_send_result(
        self, **fields: Unpack[GetGroupMsgSendResultBody]
    ) -> GetGroupMsgSendResultResponse:
        """接口英文名：get_groupmsg_send_result.

        该接口用于获取企业群发成员执行结果。

        https://developer.work.weixin.qq.com/document/path/93338

        Args:
            **fields: GetGroupMsgSendResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                msg_id: 必填。群发消息的id，通过接口返回，协议字段 msgid。
                user_id: 必填。成员标识，协议字段 userid。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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
            **fields: GetGroupMsgTaskBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                msg_id: 必填。群发消息的id，通过接口返回，协议字段 msgid。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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
            **fields: GetInterceptRuleBody 定义的关键字参数。
                rule_id: 必填。规则id。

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
            **fields: GetMomentCommentsBody 定义的关键字参数。
                moment_id: 必填。朋友圈id,仅支持企业发表的朋友圈id。
                user_id: 必填。成员标识，协议字段 userid。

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
            **fields: GetMomentCustomerListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                moment_id: 必填。朋友圈id,仅支持企业发表的朋友圈id。
                user_id: 必填。成员标识，协议字段 userid。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。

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

        查询跨度不能超过30天。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。朋友圈记录开始时间。Unix时间戳。
                end_time: 必填。朋友圈记录结束时间。Unix时间戳。
                creator: 朋友圈创建人的userid。
                filter_type: 朋友圈类型。0：企业发表 1：个人发表 2：所有，包括个人创建以及企业创建，默认情况下为所有类型。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。

        Returns:
            GetMomentListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_list",
            json=self._checked_body(
                GetMomentListBody,
                fields,
                max_days=30,
            ),
            result_processor=response_parser(GetMomentListResponse),
        )

    def get_moment_send_result(
        self, **fields: Unpack[GetMomentSendResultBody]
    ) -> GetMomentSendResultResponse:
        """接口英文名：get_moment_send_result.

        该接口用于获取客户朋友圈发表后的可见客户列表。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentSendResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                moment_id: 必填。朋友圈id,仅支持企业发表的朋友圈id。
                user_id: 必填。成员标识，协议字段 userid。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。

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
            **fields: GetMomentTaskBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                moment_id: 必填。朋友圈id,仅支持企业发表的朋友圈id。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。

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
            params=BoundedJobIdParams(job_id=job_id).to_payload(),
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

    def get_pending_subsciber(
        self, **fields: Unpack[GetPendingSubsciberBody]
    ) -> GetPendingSubsciberResponse:
        """接口英文名：get_pending_subsciber.

        该接口用于获取家长信息。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: GetPendingSubsciberBody 定义的关键字参数。
                foreign_key: 必填。唯一关联家长手机号的自定义标识。同一手机号须使用同一标识，不同号码不能复用。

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
            **fields: GetProductAlbumBody 定义的关键字参数。
                product_id: 必填。商品id。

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
            **fields: GetProductAlbumListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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
            **fields: GetStrategyTagListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                strategy_id: 规则组id。
                tag_id: 要查询的标签id。
                group_id: 要查询的标签组id，返回该标签组以及其下的所有标签信息。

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
            **fields: ListPendingSubsciberBody 定义的关键字参数。
                offset: 必填。分页，偏移量。
                limit: 必填。分页，预期请求的数据量。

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
            **fields: ListSubscriberBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 用于筛选的标签 ID。标签组须先展开为具体标签。
                offset: 分页查询的偏移量，默认为0。
                limit: 分页查询的每页大小，默认为1000条， 最大为10000条，大于10000条则按10000处理。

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
            **fields: MarkTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                external_user_id: 必填。外部联系人userid，协议字段 external_userid。
                add_tag: 要标记的标签列表。
                remove_tag: 要移除的标签列表。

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

    def remind_group_msg_send(
        self, **fields: Unpack[RemindGroupMsgSendBody]
    ) -> StatusResponse:
        """接口英文名：remind_groupmsg_send.

        该接口用于提醒成员群发。

        https://developer.work.weixin.qq.com/document/path/97610

        Args:
            **fields: RemindGroupMsgSendBody 定义的关键字参数。
                msg_id: 必填。群发消息的id，通过接口返回，协议字段 msgid。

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
            **fields: RemoveSubscriberBody 定义的关键字参数。
                external_user_id: 必填。需要剔除的外部关注者id列表，最多200个，协议字段 external_userid。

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

    def set_subscribe_mode(
        self, **fields: Unpack[SetSubscribeModeBody]
    ) -> StatusResponse:
        """接口英文名：set_subscribe_mode.

        该接口用于设置关注「学校通知」的模式。

        https://developer.work.weixin.qq.com/document/path/92318

        Args:
            **fields: SetSubscribeModeBody 定义的关键字参数。
                subscribe_mode: 必填。关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入。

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
    ) -> ToServiceExternalUserIdResponse:
        """接口英文名：to_service_external_userid.

        该接口用于代开发应用external_userid转换。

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

    def transfer_result(
        self, **fields: Unpack[TransferResultBody]
    ) -> TransferResultResponse:
        """接口英文名：transfer_result.

        该接口用于查询客户接替状态。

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

    def update_intercept_rule(
        self, **fields: Unpack[UpdateInterceptRuleBody]
    ) -> StatusResponse:
        """接口英文名：update_intercept_rule.

        该接口用于修改敏感词规则。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: UpdateInterceptRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                rule_id: 必填。规则id。
                rule_name: 规则名称，长度1~20个utf8字符。
                word_list: 敏感词列表，敏感词长度1~32个utf8字符，列表大小不能超过300个。
                extra_rule: 额外的规则。可传 semantics_list。
                intercept_type: 拦截方式，1:警告并拦截发送；2:仅发警告。
                add_applicable_range: 需要新增的使用范围。可传 user_list、department_list。
                remove_applicable_range: 需要删除的使用范围。可传 user_list、department_list。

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
            **fields: UpdatePendingSubsciberBody 定义的关键字参数。
                student_name: 必填。学生名字。
                tag_id: 必填。标签id。
                mobile: 必填。手机号。
                relation: 必填。与学生的关系。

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
            **fields: UpdateProductAlbumBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                product_id: 必填。商品id。
                description: 商品的名称、特色等;不超过300个字。
                price: 商品的价格，单位为分；最大不超过5万元。
                product_sn: 商品编码；不超过128个字节；只能输入数字和字母。
                attachments: 附件类型，仅支持image，最多不超过9个附件。每项可传 type、image。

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
