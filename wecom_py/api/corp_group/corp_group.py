"""上下游企业通讯录与标识转换接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.corp_group.corp_group import (
    ExternalUserIdToPendingIdBody,
    ExternalUserIdToPendingIdResponse,
    GetCorpSharedChainListBody,
    GetCorpSharedChainListResponse,
    GetResultResponse,
    ImportChainContactBody,
    ImportChainContactResponse,
    UnionIdToExternalUserIdBody,
    UnionIdToExternalUserIdResponse,
    UnionIdToPendingIdBody,
    UnionIdToPendingIdResponse,
)
from ...models.query import BoundedJobIdParams
from .. import WorkAPI


class CorpGroupAPI(WorkAPI):
    """导入上下游联系人、查询共享关系并转换客户标识."""

    def external_user_id_to_pending_id(
        self, **fields: Unpack[ExternalUserIdToPendingIdBody]
    ) -> ExternalUserIdToPendingIdResponse:
        """接口英文名：external_userid_to_pending_id.

        该接口用于external_userid查询pending_id。

        https://developer.work.weixin.qq.com/document/path/97357

        Args:
            **fields: ExternalUserIdToPendingIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                external_user_id: 必填。上游或下游企业外部联系人id，最多同时查询100个，协议字段 external_userid。
                chat_id: 群id，如果有传入该参数，则只检查群主是否在可见范围，同时会忽略在该群以外的external_userid。
                    如果不传入该参数，则只检查客户跟进人是否在可见范围内。

        Returns:
            ExternalUserIdToPendingIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/batch/external_userid_to_pending_id",
            json=self._checked_body(ExternalUserIdToPendingIdBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(ExternalUserIdToPendingIdResponse),
        )

    def get_corp_shared_chain_list(
        self, **fields: Unpack[GetCorpSharedChainListBody]
    ) -> GetCorpSharedChainListResponse:
        """接口英文名：get_corp_shared_chain_list.

        该接口用于获取下级企业加入的上下游。

        须使用上游企业的自建或代开发应用凭据，且目标企业须在应用可见范围内。

        https://developer.work.weixin.qq.com/document/path/97442

        Args:
            **fields: GetCorpSharedChainListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                corp_id: 已加入企业id，协议字段 corpid。

        Returns:
            GetCorpSharedChainListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/get_corp_shared_chain_list",
            json=wire_body(GetCorpSharedChainListBody, fields),
            identities=("self-built", "customized"),
            result_processor=response_parser(GetCorpSharedChainListResponse),
        )

    @renamed_keywords(jobid="job_id")
    def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：getresult.

        该接口用于获取异步任务结果。

        https://developer.work.weixin.qq.com/document/path/95823

        Args:
            job_id: 提交任务时接口返回的任务 ID。

        Returns:
            GetResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/corpgroup/getresult",
            allow_retry=True,
            params=BoundedJobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetResultResponse),
        )

    def import_chain_contact(
        self, **fields: Unpack[ImportChainContactBody]
    ) -> ImportChainContactResponse:
        """接口英文名：import_chain_contact.

        该接口用于批量导入上下游联系人。

        https://developer.work.weixin.qq.com/document/path/95821

        Args:
            **fields: ImportChainContactBody 定义的关键字参数。
                chain_id: 必填。上下游id。文件中的联系人将会被导入此上下游中。
                contact_list: 必填。上下游联系人列表。这些联系人将会被导入此上下游中。
                    每项可传 corp_name、group_path、custom_id 等。

        Returns:
            ImportChainContactResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/import_chain_contact",
            json=self._checked_body(ImportChainContactBody, fields),
            result_processor=response_parser(ImportChainContactResponse),
        )

    def union_id_to_external_user_id(
        self, **fields: Unpack[UnionIdToExternalUserIdBody]
    ) -> UnionIdToExternalUserIdResponse:
        """接口英文名：unionid_to_external_userid.

        该接口用于将 unionid 转换为上下游已添加客户的 external_userid。

        须使用已认证上游企业共享的自建或代开发应用凭据，应用须有客户联系权限。

        https://developer.work.weixin.qq.com/document/path/95818

        Args:
            **fields: UnionIdToExternalUserIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                union_id: 必填。微信客户的unionid，协议字段 unionid。
                open_id: 必填。微信客户的openid，协议字段 openid。
                corp_id: 需要换取的企业corpid，不填则拉取所有企业，协议字段 corpid。
                mass_call_ticket: 数据初始化时使用的大批量调用票据，受获取和使用次数限制。

        Returns:
            UnionIdToExternalUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/unionid_to_external_userid",
            json=self._checked_body(UnionIdToExternalUserIdBody, fields),
            identities=("self-built", "customized"),
            result_processor=response_parser(UnionIdToExternalUserIdResponse),
        )

    def union_id_to_pending_id(
        self, **fields: Unpack[UnionIdToPendingIdBody]
    ) -> UnionIdToPendingIdResponse:
        """接口英文名：unionid_to_pending_id.

        该接口用于unionid查询pending_id。

        https://developer.work.weixin.qq.com/document/path/97357

        Args:
            **fields: UnionIdToPendingIdBody 定义的关键字参数。
                union_id: 必填。微信客户的unionid，协议字段 unionid。
                open_id: 必填。微信客户的openid，协议字段 openid。

        Returns:
            UnionIdToPendingIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/unionid_to_pending_id",
            identities=("self-built", "customized"),
            json=self._checked_body(UnionIdToPendingIdBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(UnionIdToPendingIdResponse),
        )
