"""企业微信 corp_group.corp 接口."""

from typing_extensions import Unpack

from ...core.models import AccessTokenResponse, BinaryFlag, JSONValue, StatusResponse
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

        须使用上游企业的自建或代开发应用凭据，查询范围取决于应用的可见范围与上下游配置。corp_id 和 pending_corp_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/95820

        Args:
            **fields: GetChainCorpInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chain_id: 必填。上下游id。
                corp_id: 已加入企业id，协议字段 corpid。
                pending_corp_id: 待加入企业id（corpid和pending_corpid至少填一个，同时填corpid生效，
                    协议字段 pending_corpid。

        Returns:
            GetChainCorpInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/get_chain_corpinfo",
            json=self._checked_body(
                GetChainCorpInfoBody,
                fields,
                any_of=("corp_id", "pending_corp_id"),
            ),
            identities=("self-built", "customized"),
            result_processor=response_parser(GetChainCorpInfoResponse),
        )

    def get_chain_corp_info_list(
        self, **fields: Unpack[GetChainCorpInfoListBody]
    ) -> GetChainCorpInfoListResponse:
        """接口英文名：get_chain_corpinfo_list.

        该接口用于获取企业上下游通讯录分组下的企业详情列表。

        须使用上游企业的自建或代开发应用凭据，查询范围取决于应用的可见范围与上下游配置。

        https://developer.work.weixin.qq.com/document/path/95820

        Args:
            **fields: GetChainCorpInfoListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chain_id: 必填。上下游id。
                group_id: 分组id。填写此参数返回指定分组，不填则返回全部分组，协议字段 groupid。
                need_pending: 是否需要返回未加入的企业。默认不返回。
                cursor: 开启分页使用，传入返回值next_cursor。
                limit: >0开启分页功能。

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
            identities=("self-built", "customized"),
            result_processor=response_parser(GetChainCorpInfoListResponse),
        )

    def get_chain_group(
        self, **fields: Unpack[GetChainGroupBody]
    ) -> GetChainGroupResponse:
        """接口英文名：get_chain_group.

        该接口用于获取上下游通讯录分组。

        须使用上游企业的自建或代开发应用凭据，查询范围取决于应用的可见范围与上下游配置。

        https://developer.work.weixin.qq.com/document/path/95820

        Args:
            **fields: GetChainGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chain_id: 必填。上下游id。
                group_id: 分组id。填写此参数返回指定分组，不填则返回全部分组，协议字段 groupid。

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
            identities=("self-built", "customized"),
            result_processor=response_parser(GetChainGroupResponse),
        )

    def get_chain_list(self) -> GetChainListResponse:
        """接口英文名：get_chain_list.

        该接口用于获取上下游列表。

        须使用上游企业的自建或代开发应用凭据，查询范围取决于应用的可见范围与上下游配置。

        https://developer.work.weixin.qq.com/document/path/95820

        Returns:
            GetChainListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/corpgroup/corp/get_chain_list",
            allow_retry=True,
            identities=("self-built", "customized"),
            result_processor=response_parser(GetChainListResponse),
        )

    def get_chain_user_custom_id(
        self, **fields: Unpack[GetChainUserCustomIdBody]
    ) -> GetChainUserCustomIdResponse:
        """接口英文名：get_chain_user_custom_id.

        该接口用于查询成员自定义id。

        须使用上游企业的自建或代开发应用凭据，且目标企业须在应用可见范围内。

        https://developer.work.weixin.qq.com/document/path/97441

        Args:
            **fields: GetChainUserCustomIdBody 定义的关键字参数。
                chain_id: 必填。上下游id。
                corp_id: 必填。已加入企业id，协议字段 corpid。
                user_id: 必填。成员标识，协议字段 userid。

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
            identities=("self-built", "customized"),
            result_processor=response_parser(GetChainUserCustomIdResponse),
        )

    @renamed_keywords(corpid="corp_id", agentid="agent_id")
    @validate_request
    def get_token(
        self,
        *,
        corp_id: str,
        agent_id: int,
        business_type: BinaryFlag = 0,
        **fields: JSONValue,
    ) -> AccessTokenResponse:
        """接口英文名：gettoken.

        该接口用于获取下级或下游企业中已授权应用的调用凭据。

        https://developer.work.weixin.qq.com/document/path/93359

        Args:
            corp_id: 已授权的下级或下游企业 ID。
            agent_id: 目标企业应用 ID。
            business_type: 0 表示企业互联或局校互联，1 表示上下游企业。
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            AccessTokenResponse 对象，包含 access_token 和有效秒数。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/gettoken",
            dedicated=True,
            identities=("self-built", "customized"),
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

        须使用上级或上游企业的自建应用或第三方应用凭据。

        https://developer.work.weixin.qq.com/document/path/93403

        Args:
            **fields: ListAppShareInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                business_type: 填0则为企业互联/局校互联，填1则表示上下游企业。
                corp_id: 下级/下游企业corpid，若指定该参数则表示拉取该下级/下游企业的应用共享信息，协议字段 corpid。
                limit: 返回的最大记录数，整型，最大值100，默认情况或者值为0表示下拉取全量数据，建议分页拉取或者通过指定corpid参数拉取。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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
            identities=("self-built", "third-party"),
            result_processor=response_parser(ListAppShareInfoResponse),
        )

    def remove_corp(self, **fields: Unpack[RemoveCorpBody]) -> StatusResponse:
        """接口英文名：remove_corp.

        该接口用于移除企业。

        上游企业须已验证，并将自建应用配置为可调用上下游接口的应用。corp_id 和 pending_corp_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/95822

        Args:
            **fields: RemoveCorpBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chain_id: 必填。上下游id。
                corp_id: 需要移除的下游企业corpid，协议字段 corpid。
                pending_corp_id: 需要移除的未加入下游企业corpid，corpid和pending_corpid至少填一个，
                    都填corpid生效，协议字段 pending_corpid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/corp/remove_corp",
            json=self._checked_body(
                RemoveCorpBody,
                fields,
                any_of=("corp_id", "pending_corp_id"),
            ),
            identities=("self-built",),
            result_processor=response_parser(StatusResponse),
        )
