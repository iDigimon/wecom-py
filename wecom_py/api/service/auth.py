"""服务商与套件取证、应用授权及网页授权接口."""

from typing_extensions import Unpack

from ...core.models import AccessTokenResponse, JSONValue, StatusResponse
from ...core.responses import response_parser
from ...models.credentials import (
    ProviderTokenRequest,
    ProviderTokenResponse,
    SuiteTokenResponse,
)
from ...models.query import BoundedCodeParams
from ...models.service.auth import (
    BatchAuthBody,
    BatchAuthResponse,
    GetAuthInfoResponse,
    GetAuthInfoV2Response,
    GetCustomizedAuthUrlBody,
    GetCustomizedAuthUrlResponse,
    GetPermanentCodeRequestBody,
    GetPermanentCodeResponse,
    GetPermanentCodeV2Response,
    GetPreAuthCodeResponse,
    GetUserDetail3rdBody,
    GetUserDetail3rdResponse,
    GetUserInfo3rdResponse,
    SetSessionInfoBody,
)
from .. import WorkAPI


class AuthAPI(WorkAPI):
    """获取服务商和套件凭据，处理应用授权与网页授权."""

    def batch_auth(self, **fields: Unpack[BatchAuthBody]) -> BatchAuthResponse:
        """接口英文名：batch_auth.

        该接口用于安装第三方应用。

        https://developer.work.weixin.qq.com/document/path/92823

        Args:
            **fields: BatchAuthBody 定义的关键字参数。
                auth_app: 必填。每项为一个待安装的第三方应用授权对象，嵌套键使用协议原名。

        Returns:
            BatchAuthResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/batch_auth",
            json=self._checked_body(BatchAuthBody, fields),
            result_processor=response_parser(BatchAuthResponse),
        )

    def del_contact_auth(self) -> StatusResponse:
        """接口英文名：del_contact_auth.

        该接口用于取消授权通讯录应用。

        https://developer.work.weixin.qq.com/document/path/92824

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/service/del_contact_auth",
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    def get_auth_info(self) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info.

        该接口用于查询企业授权信息及微信插件关注二维码。

        https://developer.work.weixin.qq.com/document/path/90604

        Returns:
            GetAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        client = self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_auth_info",
            dedicated=True,
            identities=("third-party",),
            json=client._corp_authorization(),
            credential="suite",
            result_processor=response_parser(GetAuthInfoResponse),
        )

    def get_auth_info_v2(self) -> GetAuthInfoV2Response:
        """接口英文名：get_auth_info.

        该接口用于查询企业授权信息（V2，不获取插件二维码）。

        https://developer.work.weixin.qq.com/document/path/100779

        Returns:
            GetAuthInfoV2Response 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        client = self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/v2/get_auth_info",
            dedicated=True,
            identities=("third-party",),
            json=client._corp_authorization(),
            credential="suite",
            result_processor=response_parser(GetAuthInfoV2Response),
        )

    def get_corp_token(self) -> AccessTokenResponse:
        """接口英文名：get_corp_token.

        该接口用于获取第三方应用在授权企业的调用凭据。

        https://developer.work.weixin.qq.com/document/path/90605

        Returns:
            AccessTokenResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        client = self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_corp_token",
            dedicated=True,
            identities=("third-party",),
            json=client._corp_authorization(),
            credential="suite",
            result_processor=response_parser(AccessTokenResponse),
        )

    def get_customized_auth_url(
        self, **fields: Unpack[GetCustomizedAuthUrlBody]
    ) -> GetCustomizedAuthUrlResponse:
        """接口英文名：get_customized_auth_url.

        该接口用于获取带参授权链接。

        https://developer.work.weixin.qq.com/document/path/98744

        Args:
            **fields: GetCustomizedAuthUrlBody 定义的关键字参数。
                state: 必填。state值，可以填写a-zA-Z0-9，长度不可超过32个字节。当扫带参二维码授权代开发模版时，接口会返回该state值。
                template_id_list: 必填。代开发自建应用模版ID列表，数量不能超过9个，协议字段 templateid_list。

        Returns:
            GetCustomizedAuthUrlResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_customized_auth_url",
            json=self._checked_body(GetCustomizedAuthUrlBody, fields),
            credential="provider",
            result_processor=response_parser(GetCustomizedAuthUrlResponse),
        )

    def get_permanent_code(
        self, *, auth_code: str, **fields: JSONValue
    ) -> GetPermanentCodeResponse:
        """接口英文名：get_permanent_code.

        该接口用于获取企业永久授权码。

        https://developer.work.weixin.qq.com/document/path/90603

        Args:
            auth_code: 企业完成授权后供服务商换取永久授权码的临时授权码。
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetPermanentCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_permanent_code",
            json=self._checked_body(
                GetPermanentCodeRequestBody, {"auth_code": auth_code, **fields}
            ),
            credential="suite",
            result_processor=response_parser(GetPermanentCodeResponse),
        )

    def get_permanent_code_v2(
        self, *, auth_code: str, **fields: JSONValue
    ) -> GetPermanentCodeV2Response:
        """接口英文名：get_permanent_code.

        该接口用于通过临时授权码换取企业永久授权码及授权信息。

        https://developer.work.weixin.qq.com/document/path/100776

        Args:
            auth_code: 企业完成授权后供服务商换取永久授权码的临时授权码。
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetPermanentCodeV2Response 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/v2/get_permanent_code",
            json=self._checked_body(
                GetPermanentCodeRequestBody, {"auth_code": auth_code, **fields}
            ),
            credential="suite",
            result_processor=response_parser(GetPermanentCodeV2Response),
        )

    def get_pre_auth_code(self) -> GetPreAuthCodeResponse:
        """接口英文名：get_pre_auth_code.

        该接口用于获取预授权码。

        https://developer.work.weixin.qq.com/document/path/90601

        Returns:
            GetPreAuthCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/service/get_pre_auth_code",
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetPreAuthCodeResponse),
        )

    def get_provider_token(self) -> ProviderTokenResponse:
        """接口英文名：get_provider_token.

        该接口用于获取服务商的接口调用凭据。

        https://developer.work.weixin.qq.com/document/path/91200

        Returns:
            ProviderTokenResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        self.client._require_role("provider")
        return self._request(
            "POST",
            "/cgi-bin/service/get_provider_token",
            identities=("provider",),
            json=ProviderTokenRequest(
                corp_id=self.client._require_credential("corp_id"),
                provider_secret=self.client._require_credential("provider_secret"),
            ).to_payload(),
            credential=None,
            result_processor=response_parser(ProviderTokenResponse),
        )

    def get_suite_token(self) -> SuiteTokenResponse:
        """接口英文名：get_suite_token.

        该接口用于获取第三方应用或代开发模板的调用凭据。

        https://developer.work.weixin.qq.com/document/path/90600
        https://developer.work.weixin.qq.com/document/path/97162

        Returns:
            SuiteTokenResponse 对象，保留微信返回的业务字段。

        Raises:
            RuntimeError: 客户端已经关闭。
            TicketError: 套件票据为空白、已过期或无法读取。
            WorkAPIError: 企业微信拒绝本次操作。
        """
        client = self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_suite_token",
            identities=("suite", "third-party"),
            json=client._suite_credentials(),
            credential=None,
            result_processor=response_parser(SuiteTokenResponse),
        )

    def get_user_detail_3rd(
        self, **fields: Unpack[GetUserDetail3rdBody]
    ) -> GetUserDetail3rdResponse:
        """接口英文名：getuserdetail3rd.

        该接口用于获取访问用户敏感信息。

        https://developer.work.weixin.qq.com/document/path/91122

        Args:
            **fields: GetUserDetail3rdBody 定义的关键字参数。
                user_ticket: 必填。成员票据。

        Returns:
            GetUserDetail3rdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/auth/getuserdetail3rd",
            json=self._checked_body(GetUserDetail3rdBody, fields),
            credential="suite",
            result_processor=response_parser(GetUserDetail3rdResponse),
        )

    def get_user_info_3rd(self, *, code: str) -> GetUserInfo3rdResponse:
        """接口英文名：getuserinfo3rd.

        该接口用于获取访问用户身份。

        https://developer.work.weixin.qq.com/document/path/91121

        Args:
            code: 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfo3rdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/service/auth/getuserinfo3rd",
            params=BoundedCodeParams(code=code).to_payload(),
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )

    def set_session_info(self, **fields: Unpack[SetSessionInfoBody]) -> StatusResponse:
        """接口英文名：set_session_info.

        该接口用于设置授权配置。

        https://developer.work.weixin.qq.com/document/path/90602

        Args:
            **fields: SetSessionInfoBody 定义的关键字参数。
                pre_auth_code: 必填。预授权码。
                session_info: 必填。本次授权过程中需要用到的会话信息。可传 appid、auth_type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/set_session_info",
            json=self._checked_body(SetSessionInfoBody, fields),
            credential="suite",
            result_processor=response_parser(StatusResponse),
        )
