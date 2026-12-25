"""企业通讯录成员接口."""

from typing import List

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import JSONValue, StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.query import (
    BoundedUserIdParams,
    CodeParams,
    MemberDepartmentParams,
    UserIdParams,
)
from ..models.user import (
    AuthorizedListIdResponse,
    BatchDeleteRequestBody,
    CheckMemberAuthBody,
    CheckMemberAuthResponse,
    ContactListIdResponse,
    ConvertToOpenIdRequestBody,
    ConvertToOpenIdResponse,
    ConvertToUserIdRequestBody,
    ConvertToUserIdResponse,
    CreateBody,
    CreateRequestBody,
    CreateResponse,
    GetResponse,
    GetUserIdBody,
    GetUserIdByEmailBody,
    GetUserIdByEmailResponse,
    GetUserIdResponse,
    GetUserInfoResponse,
    InviteBody,
    InviteResponse,
    ListIdBody,
    ListIdResponse,
    ListMemberAuthBody,
    ListMemberAuthResponse,
    ListResponse,
    ListSelectedTicketUserBody,
    ListSelectedTicketUserResponse,
    OpenUserIdToUserIdBody,
    OpenUserIdToUserIdResponse,
    SimpleListResponse,
    TfaSuccBody,
    UpdateBody,
    UpdateRequestBody,
    UserIdToOpenUserIdBody,
    UserIdToOpenUserIdResponse,
)
from . import WorkAPI


class UserAPI(WorkAPI):
    """管理企业通讯录成员."""

    @renamed_keywords(userid="user_id")
    def auth_succ(self, *, user_id: str) -> StatusResponse:
        """接口英文名：authsucc.

        该接口用于登录二次验证。

        https://developer.work.weixin.qq.com/document/path/90203

        Args:
            user_id: 企业通讯录中的成员 UserID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/user/authsucc",
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(useridlist="user_id_list")
    def batch_delete(
        self, *, user_id_list: List[str], **fields: JSONValue
    ) -> StatusResponse:
        """接口英文名：batchdelete.

        该接口用于批量删除成员。

        仅通讯录同步助手或第三方通讯录应用可调用。

        https://developer.work.weixin.qq.com/document/path/90199

        Args:
            user_id_list: 要从企业通讯录中删除的成员 UserID 列表。
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/batchdelete",
            identities=("contacts", "third-party"),
            json=self._checked_body(
                BatchDeleteRequestBody, {"user_id_list": user_id_list, **fields}
            ),
            unsupported=("customized",),
            result_processor=response_parser(StatusResponse),
        )

    def check_member_auth(
        self, **fields: Unpack[CheckMemberAuthBody]
    ) -> CheckMemberAuthResponse:
        """接口英文名：check_member_auth.

        该接口用于查询成员用户是否已授权。

        https://developer.work.weixin.qq.com/document/path/94514

        Args:
            **fields: CheckMemberAuthBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_user_id: 企业成员的open_userid。
                    全局唯一，对于同一个服务商不同的应用open_userid是相同的；同一用户，对于不同服务商open_userid是不同的，
                    协议字段 open_userid。

        Returns:
            CheckMemberAuthResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/check_member_auth",
            json=wire_body(CheckMemberAuthBody, fields),
            result_processor=response_parser(CheckMemberAuthResponse),
        )

    @renamed_keywords(userid="user_id")
    def convert_to_open_id(
        self, *, user_id: str, **fields: JSONValue
    ) -> ConvertToOpenIdResponse:
        """接口英文名：convert_to_openid.

        该接口用于userid转openid。

        https://developer.work.weixin.qq.com/document/path/90202

        Args:
            user_id: 企业通讯录中的成员 UserID。
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            ConvertToOpenIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/convert_to_openid",
            json=self._checked_body(
                ConvertToOpenIdRequestBody, {"user_id": user_id, **fields}
            ),
            result_processor=response_parser(ConvertToOpenIdResponse),
        )

    @renamed_keywords(openid="open_id")
    def convert_to_user_id(
        self, *, open_id: str, **fields: JSONValue
    ) -> ConvertToUserIdResponse:
        """接口英文名：convert_to_userid.

        该接口用于openid转userid。

        https://developer.work.weixin.qq.com/document/path/90202

        Args:
            open_id: 要转换为企业成员 UserID 的 OpenID。
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            ConvertToUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/convert_to_userid",
            json=self._checked_body(
                ConvertToUserIdRequestBody, {"open_id": open_id, **fields}
            ),
            result_processor=response_parser(ConvertToUserIdResponse),
        )

    @renamed_keywords(userid="user_id")
    def create(
        self, *, user_id: str, name: str, **fields: Unpack[CreateBody]
    ) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建成员。

        仅通讯录同步助手或第三方通讯录应用可调用。mobile 和 email 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/90195

        Args:
            user_id: 企业通讯录中的成员 UserID。
            name: 成员姓名。
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                alias: 成员别名。长度1~64个utf8字符。
                mobile: 企业内唯一的手机号。与 email 至少提供一项，境外号码须带国际区号。
                department: 成员所属部门id列表，不超过100个。
                    当不填写department或id为0时，成员会放在其他（待设置部门）下，当填写的部门不存在时，会在其他（待设置部门）下新建对应部门。
                order: 部门内的排序值，默认为0，成员次序以创建时间从小到大排列。个数必须和参数department的个数一致，数值越大排序越前面。
                    有效的值范围是[0, 2^32)。
                position: 职务信息。长度为0~128个字符。
                gender: 性别。1表示男性，2表示女性。
                email: 企业内唯一的有效邮箱地址，6 至 64 字节，与 mobile 至少提供一项。
                biz_mail: 如果企业已开通腾讯企业邮（企业微信邮箱），设置该值可创建企业邮箱账号。长度6~64个字节，且为有效的企业邮箱格式。
                    企业内必须唯一。未填写则系统会为用户生成默认企业邮箱（由系统生成的邮箱可修改一次）。
                is_leader_in_dept: 个数必须和参数department的个数一致，表示在所在的部门内是否为部门负责人。
                    1表示为部门负责人，0表示非部门负责人。审批应用可用此标识确定上级审批人。
                direct_leader: 直属上级UserID，设置范围为企业内成员，可以设置最多1个上级。
                enable: 启用/禁用成员。1表示启用成员，0表示禁用成员。
                avatar_media_id: 成员头像的mediaid，通过接口上传图片获得的mediaid，协议字段 avatar_mediaid。
                telephone: 座机。32字节以内，由纯数字、“-”、“+”或“,”组成。
                address: 地址。长度最大128个字符。
                main_department: 成员主部门的 ID。
                ext_attr: 后台已配置的扩展属性，协议字段 extattr。须含 attrs。
                to_invite: 是否邀请该成员使用企业微信（将通过微信服务通知或短信或邮件下发邀请，每天自动下发一次，最多持续3个工作日），
                    默认值为true。
                external_position: 对外职务，如果设置了该值，则以此作为对外展示的职务，否则以position来展示。长度12个汉字内。
                external_profile: 对外展示的公司名称、视频号及自定义属性。
                    可传 external_corp_name、wechat_channels、external_attr。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/create",
            identities=("contacts", "third-party"),
            json=self._checked_body(
                CreateRequestBody,
                {"user_id": user_id, "name": name, **fields},
                any_of=("mobile", "email"),
            ),
            unsupported=("customized",),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(userid="user_id")
    def delete(self, *, user_id: str) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除成员。

        仅通讯录同步助手或第三方通讯录应用可调用。

        https://developer.work.weixin.qq.com/document/path/90198

        Args:
            user_id: 企业通讯录中的成员 UserID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/user/delete",
            identities=("contacts", "third-party"),
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
            unsupported=("customized",),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    def get(self, *, user_id: str) -> GetResponse:
        """接口英文名：get.

        该接口用于读取成员。

        https://developer.work.weixin.qq.com/document/path/90196

        Args:
            user_id: 企业通讯录中的成员 UserID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/user/get",
            allow_retry=True,
            params=BoundedUserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_user_id(self, **fields: Unpack[GetUserIdBody]) -> GetUserIdResponse:
        """接口英文名：getuserid.

        该接口用于手机号获取userid。

        https://developer.work.weixin.qq.com/document/path/95402

        Args:
            **fields: GetUserIdBody 定义的关键字参数。
                mobile: 必填。用户在企业微信通讯录中的手机号码。长度为5~32个字节。

        Returns:
            GetUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/getuserid",
            json=self._checked_body(GetUserIdBody, fields),
            result_processor=response_parser(GetUserIdResponse),
        )

    def get_user_id_by_email(
        self, **fields: Unpack[GetUserIdByEmailBody]
    ) -> GetUserIdByEmailResponse:
        """接口英文名：get_userid_by_email.

        该接口用于邮箱获取userid。

        https://developer.work.weixin.qq.com/document/path/95895

        Args:
            **fields: GetUserIdByEmailBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                email: 必填。用于查找成员的邮箱地址。默认按企业邮箱查询。
                email_type: 邮箱类型：1-企业邮箱（默认）；2-个人邮箱。

        Returns:
            GetUserIdByEmailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/get_userid_by_email",
            json=self._checked_body(GetUserIdByEmailBody, fields),
            result_processor=response_parser(GetUserIdByEmailResponse),
        )

    def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo.

        该接口用于通过授权码获取企业成员身份。

        https://developer.work.weixin.qq.com/document/path/91193
        https://developer.work.weixin.qq.com/document/path/91194
        https://developer.work.weixin.qq.com/document/path/101021

        Args:
            code: 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/user/getuserinfo",
            params=CodeParams(code=code).to_payload(),
            allow_retry=False,
            result_processor=response_parser(GetUserInfoResponse),
        )

    def invite(self, **fields: Unpack[InviteBody]) -> InviteResponse:
        """接口英文名：invite.

        该接口用于邀请成员。

        user、party 和 tag 至少提供一个非空列表。

        https://developer.work.weixin.qq.com/document/path/90975

        Args:
            **fields: InviteBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user: 成员ID列表, 最多支持1000个。
                party: 部门ID列表，最多支持100个。
                tag: 标签ID列表，最多支持100个。

        Returns:
            InviteResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/invite",
            json=wire_body(
                InviteBody,
                fields,
                any_of=("user", "party", "tag"),
            ),
            result_processor=response_parser(InviteResponse),
        )

    def list(self, *, department_id: int) -> ListResponse:
        """接口英文名：list.

        该接口用于获取部门成员详情。

        https://developer.work.weixin.qq.com/document/path/90201

        Args:
            department_id: 用于限定查询范围的部门 ID。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/user/list",
            allow_retry=True,
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    def list_id(self, **fields: Unpack[ListIdBody]) -> ListIdResponse:
        """接口英文名：list_id.

        该接口用于获取成员ID列表。

        通讯录同步凭据返回 userid，第三方应用需要通讯录编辑授权，返回 open_userid。
        同一成员可能属于多个部门。下一页的游标为空时，已读取全部关系。

        https://developer.work.weixin.qq.com/document/path/96067
        https://developer.work.weixin.qq.com/document/path/96021

        Args:
            **fields: ListIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用不填。
                limit: 分页，预期请求的数据量，取值范围 1 ~ 10000。

        Returns:
            通讯录同步返回 ContactListIdResponse，第三方授权企业返回 AuthorizedListIdResponse。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_id",
            identities=("contacts", "third-party"),
            json=wire_body(ListIdBody, fields),
            result_processor=response_parser(
                AuthorizedListIdResponse
                if self.client.role == "third-party"
                else ContactListIdResponse
            ),
        )

    def list_member_auth(
        self, **fields: Unpack[ListMemberAuthBody]
    ) -> ListMemberAuthResponse:
        """接口英文名：list_member_auth.

        该接口用于获取成员授权列表。

        https://developer.work.weixin.qq.com/document/path/94513

        Args:
            **fields: ListMemberAuthBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
                limit: 每次拉取的数据量，默认值和最大值都为1000。

        Returns:
            ListMemberAuthResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_member_auth",
            json=wire_body(ListMemberAuthBody, fields),
            result_processor=response_parser(ListMemberAuthResponse),
        )

    def list_selected_ticket_user(
        self, **fields: Unpack[ListSelectedTicketUserBody]
    ) -> ListSelectedTicketUserResponse:
        """接口英文名：list_selected_ticket_user.

        该接口用于获取选人ticket对应的用户。

        https://developer.work.weixin.qq.com/document/path/94894

        Args:
            **fields: ListSelectedTicketUserBody 定义的关键字参数。
                selected_ticket: 必填。选人组件返回的临时票据。

        Returns:
            ListSelectedTicketUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_selected_ticket_user",
            json=self._checked_body(ListSelectedTicketUserBody, fields),
            unsupported=("self-built", "customized"),
            result_processor=response_parser(ListSelectedTicketUserResponse),
        )

    def open_user_id_to_user_id(
        self, **fields: Unpack[OpenUserIdToUserIdBody]
    ) -> OpenUserIdToUserIdResponse:
        """接口英文名：openuserid_to_userid.

        该接口用于将服务商或机器人的密文成员 ID 转为企业 userid。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/95884
        https://developer.work.weixin.qq.com/document/path/101521

        Args:
            **fields: OpenUserIdToUserIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_user_id_list: 必填。open_userid列表，最多不超过1000个。
                    必须是source_agentid对应的应用所获取，协议字段 open_userid_list。
                source_agent_id: 企业授权的代开发自建应用或第三方应用的agentid，协议字段 source_agentid。

        Returns:
            OpenUserIdToUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/openuserid_to_userid",
            json=self._checked_body(OpenUserIdToUserIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(OpenUserIdToUserIdResponse),
        )

    def simple_list(self, *, department_id: int) -> SimpleListResponse:
        """接口英文名：simplelist.

        该接口用于获取部门成员。

        https://developer.work.weixin.qq.com/document/path/90200

        Args:
            department_id: 用于限定查询范围的部门 ID。

        Returns:
            SimpleListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/user/simplelist",
            allow_retry=True,
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(SimpleListResponse),
        )

    def tfa_succ(self, **fields: Unpack[TfaSuccBody]) -> StatusResponse:
        """接口英文名：tfa_succ.

        该接口用于使用二次验证。

        https://developer.work.weixin.qq.com/document/path/99500

        Args:
            **fields: TfaSuccBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。
                tfa_code: 必填。接口返回的tfa_code`tfa_code五分钟内有效且只能使用一次`。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/tfa_succ",
            identities=("self-built", "contacts"),
            json=self._checked_body(TfaSuccBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    def update(self, *, user_id: str, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新成员。

        仅通讯录同步助手或第三方通讯录应用可调用。

        https://developer.work.weixin.qq.com/document/path/90197

        Args:
            user_id: 企业通讯录中的成员 UserID。
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                name: 成员名称。长度为1~64个utf8字符。
                department: 成员所属部门id列表，不超过100个。
                order: 部门内的排序值，默认为0。当有传入department时有效。数量必须和department一致，数值越大排序越前面。
                    有效的值范围是[0, 2^32)。
                position: 职务信息。长度为0~128个utf8字符。
                mobile: 手机号码。企业内必须唯一。
                    若成员已激活企业微信，则需成员自行修改（此情况下该参数被忽略，但不会报错） ，中国大陆手机号码可省略“+86”，
                    其他国家或地区必须要带上国际码。
                gender: 性别。1表示男性，2表示女性。
                email: 邮箱。可填写企业已有的邮箱账号，方便同事获取成员的邮箱账号以发邮件。长度6~64个字节，且为有效的email格式。企业内必须唯一。
                    境外成员可用此邮箱登录企业微信。
                biz_mail: 如果企业已开通腾讯企业邮（企业微信邮箱），设置该值可创建企业邮箱账号。长度6~63个字节，且为有效的企业邮箱格式。
                    企业内必须唯一。未填写则系统会为用户生成默认企业邮箱（由系统生成的邮箱可修改一次）。
                biz_mail_alias: 企业邮箱别名。长度6~63个字节，且为有效的企业邮箱格式。企业内必须唯一，最多可设置5个别名。
                    更新时为覆盖式更新。传空结构或传空数组会清空当前企业邮箱别名。可传 item。
                is_leader_in_dept: 部门负责人字段，个数必须和department一致，表示在所在的部门内是否为负责人。0-否，1-是。
                direct_leader: 直属上级，可以设置企业范围内成员为直属上级，最多设置1个。
                enable: 启用/禁用成员。1表示启用成员，0表示禁用成员。
                avatar_media_id: 成员头像的mediaid，通过接口上传图片获得的mediaid，协议字段 avatar_mediaid。
                telephone: 座机。由1-32位的纯数字、“-”、“+”或“,”组成。
                alias: 别名。长度为1-64个utf8字符。
                address: 地址。长度最大128个字符。
                main_department: 成员主部门的 ID。
                ext_attr: 后台已配置的扩展属性，协议字段 extattr。须含 attrs。
                external_position: 对外职务，如果设置了该值，则以此作为对外展示的职务，否则以position来展示。不超过12个汉字。
                external_profile: 对外展示的公司名称、视频号及自定义属性。
                    可传 external_corp_name、wechat_channels、external_attr。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/update",
            identities=("contacts", "third-party"),
            json=self._checked_body(UpdateRequestBody, {"user_id": user_id, **fields}),
            unsupported=("customized",),
            result_processor=response_parser(StatusResponse),
        )

    def user_id_to_open_user_id(
        self, **fields: Unpack[UserIdToOpenUserIdBody]
    ) -> UserIdToOpenUserIdResponse:
        """接口英文名：userid_to_openuserid.

        该接口用于将企业 userid 转为服务商的 open_userid。

        自建应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: UserIdToOpenUserIdBody 定义的关键字参数。
                user_id_list: 必填。获取到的成员ID列表，最多不超过1000个，协议字段 userid_list。

        Returns:
            UserIdToOpenUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/userid_to_openuserid",
            json=self._checked_body(UserIdToOpenUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(UserIdToOpenUserIdResponse),
        )
