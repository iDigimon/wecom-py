"""企业微信 service.service 接口."""

from typing import Union

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import AccessTokenResponse, JSONValue, StatusResponse
from ...core.responses import media_response_parser, response_parser
from ...models.credentials import (
    ProviderTokenRequest,
    ProviderTokenResponse,
    SuiteTokenResponse,
)
from ...models.query import CodeParams
from ...models.service.service import (
    AddDeviceBody,
    AddDeviceResponse,
    BatchAuthBody,
    BatchAuthResponse,
    CorpIdToOpenCorpIdBody,
    DelDeviceBody,
    FetchDeviceLogBody,
    FinishOpenIdMigrationBody,
    GetAccountBalanceResponse,
    GetAdminListBody,
    GetAdminListResponse,
    GetAppQrCodeBody,
    GetAppQrCodeRequestBody,
    GetAuthInfoResponse,
    GetCustomizedAuthUrlBody,
    GetCustomizedAuthUrlResponse,
    GetDeviceAuthInfoBody,
    GetDeviceAuthInfoResponse,
    GetLoginInfoBody,
    GetLoginInfoResponse,
    GetOrderBody,
    GetOrderListBody,
    GetOrderListResponse,
    GetOrderResponse,
    GetPermanentCodeRequestBody,
    GetPermanentCodeResponse,
    GetPreAuthCodeResponse,
    GetRegisterCodeBody,
    GetRegisterCodeResponse,
    GetRegisterInfoBody,
    GetRegisterInfoResponse,
    GetUserInfo3rdResponse,
    ListDeviceBody,
    ListDeviceResponse,
    ProlongTryBody,
    ProlongTryResponse,
    ResetSecretNoBody,
    SetPrinterSupportStateBody,
    SetSchoolConfigBody,
    SetSessionInfoBody,
)
from .. import WorkAPI


class ServiceAPI(WorkAPI):
    """企业微信 service.service 资源."""

    def add_device(self, **fields: Unpack[AddDeviceBody]) -> AddDeviceResponse:
        """接口英文名：add_device.

        该接口用于添加设备实例。

        https://developer.work.weixin.qq.com/document/path/90626

        Args:
            **fields: AddDeviceBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 model_id、device_sn。

        Returns:
            AddDeviceResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/add_device",
            json=self._checked_body(AddDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(AddDeviceResponse),
        )

    def batch_auth(self, **fields: Unpack[BatchAuthBody]) -> BatchAuthResponse:
        """接口英文名：batch_auth.

        该接口用于安装第三方应用。

        https://developer.work.weixin.qq.com/document/path/92823

        Args:
            **fields: BatchAuthBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 auth_app。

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

    def corp_id_to_open_corp_id(
        self, **fields: Unpack[CorpIdToOpenCorpIdBody]
    ) -> StatusResponse:
        """接口英文名：corpid_to_opencorpid.

        该接口用于corpid转换。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: CorpIdToOpenCorpIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/corpid_to_opencorpid",
            json=self._checked_body(CorpIdToOpenCorpIdBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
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

    def del_device(self, **fields: Unpack[DelDeviceBody]) -> StatusResponse:
        """接口英文名：del_device.

        该接口用于删除设备实例。

        https://developer.work.weixin.qq.com/document/path/92770

        Args:
            **fields: DelDeviceBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_sn。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/del_device",
            json=self._checked_body(DelDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def fetch_device_log(self, **fields: Unpack[FetchDeviceLogBody]) -> StatusResponse:
        """接口英文名：fetch_device_log.

        该接口用于上传设备日志。

        https://developer.work.weixin.qq.com/document/path/91475

        Args:
            **fields: FetchDeviceLogBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_sn。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/fetch_device_log",
            json=self._checked_body(FetchDeviceLogBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def finish_open_id_migration(
        self, **fields: Unpack[FinishOpenIdMigrationBody]
    ) -> StatusResponse:
        """接口英文名：finish_openid_migration.

        该接口用于代开发应用设置迁移完成。

        https://developer.work.weixin.qq.com/document/path/96518

        Args:
            **fields: FinishOpenIdMigrationBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 corp_id、open_id_type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/finish_openid_migration",
            json=self._checked_body(FinishOpenIdMigrationBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def get_account_balance(self) -> GetAccountBalanceResponse:
        """接口英文名：get_account_balance.

        该接口用于充值账户余额查询。

        https://developer.work.weixin.qq.com/document/path/100137

        Returns:
            GetAccountBalanceResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/service/get_account_balance",
            credential="provider",
            result_processor=response_parser(GetAccountBalanceResponse),
        )

    def get_admin_list(
        self, **fields: Unpack[GetAdminListBody]
    ) -> GetAdminListResponse:
        """接口英文名：get_admin_list.

        该接口用于获取应用的管理员列表。

        https://developer.work.weixin.qq.com/document/path/90791

        Args:
            **fields: GetAdminListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 auth_corp_id、agent_id。

        Returns:
            GetAdminListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_admin_list",
            json=self._checked_body(GetAdminListBody, fields),
            credential="suite",
            result_processor=response_parser(GetAdminListResponse),
        )

    def get_app_qr_code(
        self, **fields: Unpack[GetAppQrCodeBody]
    ) -> Union[bytes, StatusResponse]:
        """接口英文名：get_app_qrcode.

        该接口用于获取应用二维码。

        调用方须使用第三方客户端，suite_id 由客户端提供。

        https://developer.work.weixin.qq.com/document/path/95430

        Args:
            **fields: GetAppQrCodeBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            返回二维码图片字节或含图片地址的 StatusResponse。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        self.client._require_role("third-party")
        if "suite_id" in fields:
            raise ValueError("Configure suite_id on the third-party client")
        return self._request(
            "POST",
            "/cgi-bin/service/get_app_qrcode",
            json=self._checked_body(
                GetAppQrCodeRequestBody,
                {"suite_id": self.client._require_credential("suite_id"), **fields},
            ),
            credential="suite",
            allow_binary=True,
            response_decoder=self.client.response_decoder.download,
            result_processor=self._downloads(
                media_response_parser(StatusResponse), "qrcode"
            ),
        )

    def get_auth_info(self) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info.

        该接口用于查询授权企业的应用授权信息。

        https://developer.work.weixin.qq.com/document/path/90604

        Returns:
            GetAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_auth_info",
            json=self.client._corp_authorization(),
            credential="suite",
            result_processor=response_parser(GetAuthInfoResponse),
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
        self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_corp_token",
            json=self.client._corp_authorization(),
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
            **fields: GetCustomizedAuthUrlBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 state、template_id_list。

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

    def get_device_auth_info(
        self, **fields: Unpack[GetDeviceAuthInfoBody]
    ) -> GetDeviceAuthInfoResponse:
        """接口英文名：get_device_auth_info.

        该接口用于查询设备绑定信息。

        https://developer.work.weixin.qq.com/document/path/90753

        Args:
            **fields: GetDeviceAuthInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_sn。

        Returns:
            GetDeviceAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_device_auth_info",
            json=self._checked_body(GetDeviceAuthInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetDeviceAuthInfoResponse),
        )

    def get_login_info(
        self, **fields: Unpack[GetLoginInfoBody]
    ) -> GetLoginInfoResponse:
        """接口英文名：get_login_info.

        该接口用于获取登录服务商网站的用户信息。

        使用服务商凭据，查询字段为 access_token。

        https://developer.work.weixin.qq.com/document/path/91125

        Args:
            **fields: GetLoginInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 auth_code。

        Returns:
            GetLoginInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_login_info",
            json=self._checked_body(GetLoginInfoBody, fields),
            credential="provider",
            token_param="access_token",
            result_processor=response_parser(GetLoginInfoResponse),
        )

    def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于获取订单详情。

        https://developer.work.weixin.qq.com/document/path/91909

        Args:
            **fields: GetOrderBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 order_id。

        Returns:
            GetOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_order",
            json=self._checked_body(GetOrderBody, fields),
            credential="suite",
            result_processor=response_parser(GetOrderResponse),
        )

    def get_order_list(
        self, **fields: Unpack[GetOrderListBody]
    ) -> GetOrderListResponse:
        """接口英文名：get_order_list.

        该接口用于获取订单列表。

        https://developer.work.weixin.qq.com/document/path/91910

        Args:
            **fields: GetOrderListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            GetOrderListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_order_list",
            json=self._checked_body(GetOrderListBody, fields),
            credential="suite",
            result_processor=response_parser(GetOrderListResponse),
        )

    def get_permanent_code(
        self, *, auth_code: str, **fields: JSONValue
    ) -> GetPermanentCodeResponse:
        """接口英文名：get_permanent_code.

        该接口用于获取企业永久授权码。

        https://developer.work.weixin.qq.com/document/path/90603

        Args:
            auth_code: 企业完成授权后供服务商换取永久授权码的临时授权码。
            **fields: 按协议拼写传入的额外 JSON 业务字段。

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
            json=ProviderTokenRequest(
                corp_id=self.client._require_credential("corp_id"),
                provider_secret=self.client._require_credential("provider_secret"),
            ).to_payload(),
            credential=None,
            result_processor=response_parser(ProviderTokenResponse),
        )

    def get_register_code(
        self, **fields: Unpack[GetRegisterCodeBody]
    ) -> GetRegisterCodeResponse:
        """接口英文名：get_register_code.

        该接口用于获取注册码。

        https://developer.work.weixin.qq.com/document/path/90581

        Args:
            **fields: GetRegisterCodeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 template_id。

        Returns:
            GetRegisterCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_register_code",
            json=self._checked_body(GetRegisterCodeBody, fields),
            credential="provider",
            result_processor=response_parser(GetRegisterCodeResponse),
        )

    def get_register_info(
        self, **fields: Unpack[GetRegisterInfoBody]
    ) -> GetRegisterInfoResponse:
        """接口英文名：get_register_info.

        该接口用于查询注册状态。

        https://developer.work.weixin.qq.com/document/path/90582

        Args:
            **fields: GetRegisterInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 register_code。

        Returns:
            GetRegisterInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_register_info",
            json=self._checked_body(GetRegisterInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetRegisterInfoResponse),
        )

    def get_suite_token(self) -> SuiteTokenResponse:
        """接口英文名：get_suite_token.

        该接口用于获取第三方应用或代开发模板的调用凭据。

        https://developer.work.weixin.qq.com/document/path/90600

        Returns:
            SuiteTokenResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_suite_token",
            json=self.client._suite_credentials(),
            credential=None,
            result_processor=response_parser(SuiteTokenResponse),
        )

    def get_user_info_3rd(self, *, code: str) -> GetUserInfo3rdResponse:
        """接口英文名：getuserinfo3rd.

        该接口用于获取访问用户身份。

        https://developer.work.weixin.qq.com/document/path/91711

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
            "/cgi-bin/service/getuserinfo3rd",
            params=CodeParams(code=code).to_payload(),
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )

    def list_device(self, **fields: Unpack[ListDeviceBody]) -> ListDeviceResponse:
        """接口英文名：list_device.

        该接口用于获取设备列表。

        https://developer.work.weixin.qq.com/document/path/91346

        Args:
            **fields: ListDeviceBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListDeviceResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/list_device",
            json=wire_body(ListDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(ListDeviceResponse),
        )

    def prolong_try(self, **fields: Unpack[ProlongTryBody]) -> ProlongTryResponse:
        """接口英文名：prolong_try.

        该接口用于延长试用期。

        https://developer.work.weixin.qq.com/document/path/91913

        Args:
            **fields: ProlongTryBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 buyer_corp_id、prolong_days。

        Returns:
            ProlongTryResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/prolong_try",
            json=self._checked_body(ProlongTryBody, fields),
            credential="suite",
            result_processor=response_parser(ProlongTryResponse),
        )

    def reset_secret_no(self, **fields: Unpack[ResetSecretNoBody]) -> StatusResponse:
        """接口英文名：reset_secret_no.

        该接口用于重置设备SecretNo。

        https://developer.work.weixin.qq.com/document/path/90631

        Args:
            **fields: ResetSecretNoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_sn。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/reset_secret_no",
            json=self._checked_body(ResetSecretNoBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def set_printer_support_state(
        self, **fields: Unpack[SetPrinterSupportStateBody]
    ) -> StatusResponse:
        """接口英文名：set_printer_support_state.

        该接口用于设置打印机支持状态。

        https://developer.work.weixin.qq.com/document/path/92782

        Args:
            **fields: SetPrinterSupportStateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_sn、not_supported_printer。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/set_printer_support_state",
            json=self._checked_body(SetPrinterSupportStateBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def set_school_config(
        self, **fields: Unpack[SetSchoolConfigBody]
    ) -> StatusResponse:
        """接口英文名：set_school_config.

        该接口用于设置企业相关配置。

        https://developer.work.weixin.qq.com/document/path/92821

        Args:
            **fields: SetSchoolConfigBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/set_school_config",
            json=wire_body(SetSchoolConfigBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_session_info(self, **fields: Unpack[SetSessionInfoBody]) -> StatusResponse:
        """接口英文名：set_session_info.

        该接口用于设置授权配置。

        https://developer.work.weixin.qq.com/document/path/90602

        Args:
            **fields: SetSessionInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 pre_auth_code、session_info。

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
