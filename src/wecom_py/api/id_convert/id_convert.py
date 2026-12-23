"""企业微信 id_convert.id_convert 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.id_convert.id_convert import (
    ApplyToUpgradeChatIdBody,
    ChatIdBody,
    ChatIdResponse,
    ConvertTmpExternalUserIdBody,
    ConvertTmpExternalUserIdResponse,
    ExternalTagIdBody,
    ExternalTagIdResponse,
    OpenKfIdBody,
    OpenKfIdResponse,
    UnionIdToExternalUserIdBody,
)
from .. import WorkAPI


class IdConvertAPI(WorkAPI):
    """企业微信 id_convert.id_convert 资源."""

    def apply_to_upgrade_chat_id(
        self, **fields: Unpack[ApplyToUpgradeChatIdBody]
    ) -> StatusResponse:
        """接口英文名：apply_to_upgrade_chatid.

        该接口用于申请群ID的升级。

        自建应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99601

        Args:
            **fields: ApplyToUpgradeChatIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 upgrade_time。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/apply_to_upgrade_chatid",
            json=self._checked_body(ApplyToUpgradeChatIdBody, fields),
            unsupported=("self-built", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def chat_id(self, **fields: Unpack[ChatIdBody]) -> ChatIdResponse:
        """接口英文名：chatid.

        该接口用于批量转换升级后的客户群 ID。

        自建应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99601

        Args:
            **fields: ChatIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chat_id_list。

        Returns:
            ChatIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/chatid",
            json=self._checked_body(ChatIdBody, fields),
            unsupported=("self-built", "third-party"),
            result_processor=response_parser(ChatIdResponse),
        )

    def convert_tmp_external_user_id(
        self, **fields: Unpack[ConvertTmpExternalUserIdBody]
    ) -> ConvertTmpExternalUserIdResponse:
        """接口英文名：convert_tmp_external_userid.

        该接口用于tmp_external_userid的转换。

        https://developer.work.weixin.qq.com/document/path/98729

        Args:
            **fields: ConvertTmpExternalUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 business_type、user_type、tmp_external_user_id_list。

        Returns:
            ConvertTmpExternalUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/convert_tmp_external_userid",
            json=self._checked_body(ConvertTmpExternalUserIdBody, fields),
            result_processor=response_parser(ConvertTmpExternalUserIdResponse),
        )

    def external_tag_id(
        self, **fields: Unpack[ExternalTagIdBody]
    ) -> ExternalTagIdResponse:
        """接口英文名：external_tagid.

        该接口用于客户标签ID的转换。

        仅第三方应用或代开发应用可调用。

        https://developer.work.weixin.qq.com/document/path/96169

        Args:
            **fields: ExternalTagIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_tag_id_list。

        Returns:
            ExternalTagIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/external_tagid",
            json=self._checked_body(ExternalTagIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(ExternalTagIdResponse),
        )

    def open_kf_id(self, **fields: Unpack[OpenKfIdBody]) -> OpenKfIdResponse:
        """接口英文名：open_kfid.

        该接口用于微信客服ID的转换。

        仅第三方应用或代开发应用可调用。

        https://developer.work.weixin.qq.com/document/path/97064

        Args:
            **fields: OpenKfIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id_list。

        Returns:
            OpenKfIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/open_kfid",
            json=self._checked_body(OpenKfIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(OpenKfIdResponse),
        )

    def union_id_to_external_user_id(
        self, **fields: Unpack[UnionIdToExternalUserIdBody]
    ) -> StatusResponse:
        """接口英文名：unionid_to_external_userid.

        该接口用于unionid转换为第三方external_userid。

        仅第三方应用或代开发应用可调用。

        https://developer.work.weixin.qq.com/document/path/95900

        Args:
            **fields: UnionIdToExternalUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 union_id、open_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/unionid_to_external_userid",
            json=self._checked_body(UnionIdToExternalUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(StatusResponse),
        )

    def upgrade_chat_id_for_new_corp(self) -> StatusResponse:
        """接口英文名：upgrade_chatid_for_new_corp.

        该接口用于为代开发模板新授权的企业升级群 ID。

        https://developer.work.weixin.qq.com/document/path/99601

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/idconvert/upgrade_chatid_for_new_corp",
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )
