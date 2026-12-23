"""企业微信 corp_group.corp 接口."""

from typing_extensions import Unpack

from ...core.models import AccessTokenResponse, JSONValue, StatusResponse
from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ...models.corp_group.corp import (
    GetChainCorpInfoBody,
    GetChainCorpInfoListBody,
    GetChainCorpInfoListResponse,
    GetChainCorpInfoResponse,
    GetChainGroupBody,
    GetChainGroupResponse,
    GetChainListResponse,
    GetChainUserCustomIdBody,
    GetChainUserCustomIdResponse,
    GetTokenRequestBody,
    ListAppShareInfoBody,
    ListAppShareInfoResponse,
    RemoveCorpBody,
)
from .. import WorkAPI


class CorpAPI(WorkAPI):
    """企业微信 corp_group.corp 资源."""

    def get_chain_corp_info(
        self, **fields: Unpack[GetChainCorpInfoBody]
    ) -> GetChainCorpInfoResponse:
        """接口英文名：get_chain_corpinfo.

        该接口用于获取企业上下游通讯录下的企业信息。

        https://developer.work.weixin.qq.com/document/path/95820

        Args:
            **fields: GetChainCorpInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chain_id。

        Returns:
            GetChainCorpInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_corpinfo",
            json=self._checked_body(GetChainCorpInfoBody, fields),
            result_processor=response_parser(GetChainCorpInfoResponse),
        )

    def get_chain_corp_info_list(
        self, **fields: Unpack[GetChainCorpInfoListBody]
    ) -> GetChainCorpInfoListResponse:
        """接口英文名：get_chain_corpinfo_list.

        该接口用于获取企业上下游通讯录分组下的企业详情列表。

        https://developer.work.weixin.qq.com/document/path/95820

        Args:
            **fields: GetChainCorpInfoListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chain_id。

        Returns:
            GetChainCorpInfoListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_corpinfo_list",
            json=self._checked_body(GetChainCorpInfoListBody, fields),
            result_processor=response_parser(GetChainCorpInfoListResponse),
        )

    def get_chain_group(
        self, **fields: Unpack[GetChainGroupBody]
    ) -> GetChainGroupResponse:
        """接口英文名：get_chain_group.

        该接口用于获取上下游通讯录分组。

        https://developer.work.weixin.qq.com/document/path/95820

        Args:
            **fields: GetChainGroupBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chain_id。

        Returns:
            GetChainGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_group",
            json=self._checked_body(GetChainGroupBody, fields),
            result_processor=response_parser(GetChainGroupResponse),
        )

    def get_chain_list(self) -> GetChainListResponse:
        """接口英文名：get_chain_list.

        该接口用于获取上下游列表。

        https://developer.work.weixin.qq.com/document/path/95820

        Returns:
            GetChainListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/corpgroup/corp/get_chain_list",
            result_processor=response_parser(GetChainListResponse),
        )

    def get_chain_user_custom_id(
        self, **fields: Unpack[GetChainUserCustomIdBody]
    ) -> GetChainUserCustomIdResponse:
        """接口英文名：get_chain_user_custom_id.

        该接口用于查询成员自定义id。

        https://developer.work.weixin.qq.com/document/path/97441

        Args:
            **fields: GetChainUserCustomIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chain_id、corp_id、user_id。

        Returns:
            GetChainUserCustomIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_user_custom_id",
            json=self._checked_body(GetChainUserCustomIdBody, fields),
            result_processor=response_parser(GetChainUserCustomIdResponse),
        )

    @renamed_keywords(corpid="corp_id", agentid="agent_id")
    @validate_request
    def get_token(
        self,
        *,
        corp_id: str,
        agent_id: int,
        business_type: int = 0,
        **fields: JSONValue,
    ) -> AccessTokenResponse:
        """接口英文名：gettoken.

        该接口用于获取下级或下游企业中已授权应用的调用凭据。

        https://developer.work.weixin.qq.com/document/path/93359

        Args:
            corp_id: 已授权的下级或下游企业 ID。
            agent_id: 目标企业应用 ID。
            business_type: 0 表示企业互联或局校互联，1 表示上下游企业。
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            AccessTokenResponse 对象，包含 access_token 和有效秒数。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/gettoken",
            json=self._checked_body(
                GetTokenRequestBody,
                {
                    "corp_id": corp_id,
                    "agent_id": agent_id,
                    "business_type": business_type,
                    **fields,
                },
            ),
            unsupported=("third-party",),
            result_processor=response_parser(AccessTokenResponse),
        )

    def list_app_share_info(
        self, **fields: Unpack[ListAppShareInfoBody]
    ) -> ListAppShareInfoResponse:
        """接口英文名：list_app_share_info.

        该接口用于获取应用共享信息。

        https://developer.work.weixin.qq.com/document/path/93403

        Args:
            **fields: ListAppShareInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id。

        Returns:
            ListAppShareInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/list_app_share_info",
            json=self._checked_body(ListAppShareInfoBody, fields),
            result_processor=response_parser(ListAppShareInfoResponse),
        )

    def remove_corp(self, **fields: Unpack[RemoveCorpBody]) -> StatusResponse:
        """接口英文名：remove_corp.

        该接口用于移除企业。

        https://developer.work.weixin.qq.com/document/path/95822

        Args:
            **fields: RemoveCorpBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chain_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/remove_corp",
            json=self._checked_body(RemoveCorpBody, fields),
            result_processor=response_parser(StatusResponse),
        )
