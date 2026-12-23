"""企业微信 user 接口."""

from typing import List

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import JSONValue, StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.query import CodeParams, MemberDepartmentParams, UserIdParams
from ..models.user import (
    BatchDeleteRequestBody,
    CheckMemberAuthBody,
    CheckMemberAuthResponse,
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
    ListIdBody,
    ListIdResponse,
    ListMemberAuthBody,
    ListMemberAuthResponse,
    ListResponse,
    ListSelectedTicketUserBody,
    ListSelectedTicketUserResponse,
    SimpleListResponse,
    TfaSuccBody,
    UpdateBody,
    UpdateRequestBody,
)
from . import WorkAPI


class UserAPI(WorkAPI):
    """企业微信 user 资源."""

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

        https://developer.work.weixin.qq.com/document/path/90199

        Args:
            user_id_list: 要从企业通讯录中删除的成员 UserID 列表。
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/batchdelete",
            json=self._checked_body(
                BatchDeleteRequestBody, {"user_id_list": user_id_list, **fields}
            ),
            result_processor=response_parser(StatusResponse),
        )

    def check_member_auth(
        self, **fields: Unpack[CheckMemberAuthBody]
    ) -> CheckMemberAuthResponse:
        """接口英文名：check_member_auth.

        该接口用于查询成员用户是否已授权。

        https://developer.work.weixin.qq.com/document/path/94514

        Args:
            **fields: CheckMemberAuthBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: 按协议拼写传入的额外 JSON 业务字段。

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
            **fields: 按协议拼写传入的额外 JSON 业务字段。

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

        https://developer.work.weixin.qq.com/document/path/90195

        Args:
            user_id: 企业通讯录中的成员 UserID。
            name: 成员姓名。
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/create",
            json=self._checked_body(
                CreateRequestBody, {"user_id": user_id, "name": name, **fields}
            ),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(userid="user_id")
    def delete(self, *, user_id: str) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除成员。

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
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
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
            params=UserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_user_id_by_email(
        self, **fields: Unpack[GetUserIdByEmailBody]
    ) -> GetUserIdByEmailResponse:
        """接口英文名：get_userid_by_email.

        该接口用于邮箱获取userid。

        https://developer.work.weixin.qq.com/document/path/95895

        Args:
            **fields: GetUserIdByEmailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 email。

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

    def get_user_id(self, **fields: Unpack[GetUserIdBody]) -> GetUserIdResponse:
        """接口英文名：getuserid.

        该接口用于手机号获取userid。

        https://developer.work.weixin.qq.com/document/path/95402

        Args:
            **fields: GetUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 mobile。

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

    def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo.

        该接口用于通过授权码获取企业成员身份。

        https://developer.work.weixin.qq.com/document/path/91193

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
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    def list_id(self, **fields: Unpack[ListIdBody]) -> ListIdResponse:
        """接口英文名：list_id.

        该接口用于获取成员ID列表。

        https://developer.work.weixin.qq.com/document/path/96021

        Args:
            **fields: ListIdBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_id",
            json=wire_body(ListIdBody, fields),
            result_processor=response_parser(ListIdResponse),
        )

    def list_member_auth(
        self, **fields: Unpack[ListMemberAuthBody]
    ) -> ListMemberAuthResponse:
        """接口英文名：list_member_auth.

        该接口用于获取成员授权列表。

        https://developer.work.weixin.qq.com/document/path/94513

        Args:
            **fields: ListMemberAuthBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: ListSelectedTicketUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 selected_ticket。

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
            result_processor=response_parser(ListSelectedTicketUserResponse),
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
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(SimpleListResponse),
        )

    def tfa_succ(self, **fields: Unpack[TfaSuccBody]) -> StatusResponse:
        """接口英文名：tfa_succ.

        该接口用于使用二次验证。

        https://developer.work.weixin.qq.com/document/path/99500

        Args:
            **fields: TfaSuccBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、tfa_code。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/tfa_succ",
            json=self._checked_body(TfaSuccBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    def update(self, *, user_id: str, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新成员。

        https://developer.work.weixin.qq.com/document/path/90197

        Args:
            user_id: 企业通讯录中的成员 UserID。
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/user/update",
            json=self._checked_body(UpdateRequestBody, {"user_id": user_id, **fields}),
            result_processor=response_parser(StatusResponse),
        )
