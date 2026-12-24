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
from ...models.query import BoundedCodeParams
from ...models.service.service import (
    AddDeviceBody,
    AddDeviceResponse,
    BatchAuthBody,
    BatchAuthResponse,
    CorpIdToOpenCorpIdBody,
    CorpIdToOpenCorpIdResponse,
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
            **fields: AddDeviceBody 定义的关键字参数。
                model_id: 必填。设备的型号id，在服务商管理端添加设备型号之后，可以查看型号id。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同。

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

    def corp_id_to_open_corp_id(
        self, **fields: Unpack[CorpIdToOpenCorpIdBody]
    ) -> CorpIdToOpenCorpIdResponse:
        """接口英文名：corpid_to_opencorpid.

        该接口用于corpid转换。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: CorpIdToOpenCorpIdBody 定义的关键字参数。
                corp_id: 必填。待获取的企业ID，协议字段 corpid。

        Returns:
            CorpIdToOpenCorpIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/corpid_to_opencorpid",
            json=self._checked_body(CorpIdToOpenCorpIdBody, fields),
            credential="provider",
            result_processor=response_parser(CorpIdToOpenCorpIdResponse),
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
            **fields: DelDeviceBody 定义的关键字参数。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同。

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
            **fields: FetchDeviceLogBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节。
                hint: 提示参数，企业微信后台会将此参数透传给设备，设备可根据此参数来决定要上传哪部分日志，服务商可根据实际业务需求来使用此参数，
                    最长为128字节。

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
            **fields: FinishOpenIdMigrationBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                corp_id: 必填。待获取的企业ID，协议字段 corpid。
                open_id_type: 必填。id类型：1-userid与corpid; 3-external_userid及external_tagid，
                    协议字段 openid_type。
                agent_id: 企业应用标识，协议字段 agentid。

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
            **fields: GetAdminListBody 定义的关键字参数。
                auth_corp_id: 必填。授权方corpid，协议字段 auth_corpid。
                agent_id: 必填。企业应用标识，协议字段 agentid。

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
            **fields: GetAppQrCodeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                app_id: 第三方应用id，单应用不需要该参数，多应用旧套件才需要传该参数。若不传默认为1，协议字段 appid。
                state: state值，用于区分不同的安装渠道，可以填写a-zA-Z0-9，长度不可超过32个字节，默认为空。
                    扫应用带参二维码授权安装后，接口会返回该state值。
                style: 应用二维码样式。
                result_type: 结果返回方式，默认为返回二维码图片buffer。1：二维码图片buffer，2：二维码图片url。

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
        client = self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_auth_info",
            json=client._corp_authorization(),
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
        client = self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_corp_token",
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

    def get_device_auth_info(
        self, **fields: Unpack[GetDeviceAuthInfoBody]
    ) -> GetDeviceAuthInfoResponse:
        """接口英文名：get_device_auth_info.

        该接口用于查询设备绑定信息。

        https://developer.work.weixin.qq.com/document/path/90753

        Args:
            **fields: GetDeviceAuthInfoBody 定义的关键字参数。
                device_sn: 必填。硬件序列号。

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
            **fields: GetLoginInfoBody 定义的关键字参数。
                auth_code: 必填。oauth2.0授权企业微信管理员登录产生的code，最长为512字节。只能使用一次，5分钟未被使用自动过期。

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
            **fields: GetOrderBody 定义的关键字参数。
                order_id: 必填。订单号，协议字段 orderid。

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
            **fields: GetOrderListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。起始时间，UNIX时间戳。
                end_time: 必填。终止时间，UNIX时间戳。
                test_mode: 指定拉取正式或测试授权的订单。默认值为0，其中 0-正式授权，1-测试授权。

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
            **fields: GetRegisterCodeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                template_id: 必填。推广包ID，最长为128个字节。在“-应用管理-推广二维码”，创建的推广码详情可查看。
                corp_name: 企业名称。
                admin_name: 管理员姓名。
                admin_mobile: 管理员手机号。
                state: 用户自定义的状态值。只支持英文字母和数字，最长为128字节。若指定该参数， 接口 及 会相应返回该字段值。
                follow_user: 跟进人的userid，必须是服务商所在企业的成员。
                    若配置该值，则由该注册码创建的企业，在服务商管理后台，该企业的报备记录会自动标注跟进人员为指定成员。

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
            **fields: GetRegisterInfoBody 定义的关键字参数。
                register_code: 必填。查询的注册码，register_code生成后的查询有效期为24小时。
                    仅支持 或者返回的register_code调用。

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
        client = self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/get_suite_token",
            json=client._suite_credentials(),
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
            params=BoundedCodeParams(code=code).to_payload(),
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )

    def list_device(self, **fields: Unpack[ListDeviceBody]) -> ListDeviceResponse:
        """接口英文名：list_device.

        该接口用于获取设备列表。

        https://developer.work.weixin.qq.com/document/path/91346

        Args:
            **fields: ListDeviceBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                offset: 用于分页拉取数据，表示偏移量。
                limit: 用于分页拉取数据，表示请求的数据条数。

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
            **fields: ProlongTryBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                buyer_corp_id: 必填。购买方corpid，协议字段 buyer_corpid。
                prolong_days: 必填。延长天数。
                app_id: 仅旧套件需要填此参数，协议字段 appid。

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
            **fields: ResetSecretNoBody 定义的关键字参数。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同。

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
            **fields: SetPrinterSupportStateBody 定义的关键字参数。
                device_sn: 必填。硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同。
                not_supported_printer: 必填。是否支持打印机，1：不支持，0：支持。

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
            **fields: SetSchoolConfigBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                follow_type: 是否可以扫码填写资料加入 2：关闭 1：打开。
                auto_subscribe: 家长是否静默关注，默认为false。
                close_hongbao_invite: 是否关闭邀请红包，默认为false。
                chat_create_mode: 班级群创建方式，目前支持“自动创建”或“手动创建”两种方式，取值范围： 0：自动创建，1：手动创建，
                    默认为0。
                manual_edit: 是否允许手工编辑通讯录，默认为false。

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
