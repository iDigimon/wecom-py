"""企业微信 service.contact 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.service.contact import (
    BatchSearchBody,
    BatchSearchResponse,
    IdTranslateBody,
    IdTranslateResponse,
    SearchBody,
    SearchResponse,
    SortBody,
    SortResponse,
)
from .. import WorkAPI


class ContactAPI(WorkAPI):
    """企业微信 service.contact 资源."""

    def batch_search(self, **fields: Unpack[BatchSearchBody]) -> BatchSearchResponse:
        """接口英文名：batchsearch.

        该接口用于通讯录批量搜索。

        https://developer.work.weixin.qq.com/document/path/91844

        Args:
            **fields: BatchSearchBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 auth_corp_id、query_request_list。

        Returns:
            BatchSearchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/contact/batchsearch",
            json=self._checked_body(BatchSearchBody, fields),
            credential="provider",
            result_processor=response_parser(BatchSearchResponse),
        )

    def id_translate(self, **fields: Unpack[IdTranslateBody]) -> IdTranslateResponse:
        """接口英文名：id_translate.

        该接口用于异步通讯录id转译。

        https://developer.work.weixin.qq.com/document/path/91846

        Args:
            **fields: IdTranslateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 auth_corp_id、media_id_list。

        Returns:
            IdTranslateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/contact/id_translate",
            json=self._checked_body(IdTranslateBody, fields),
            credential="provider",
            result_processor=response_parser(IdTranslateResponse),
        )

    def search(self, **fields: Unpack[SearchBody]) -> SearchResponse:
        """接口英文名：search.

        该接口用于通讯录单个搜索。

        https://developer.work.weixin.qq.com/document/path/91844

        Args:
            **fields: SearchBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 auth_corp_id、query_word。

        Returns:
            SearchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/contact/search",
            json=self._checked_body(SearchBody, fields),
            credential="provider",
            result_processor=response_parser(SearchResponse),
        )

    def sort(self, **fields: Unpack[SortBody]) -> SortResponse:
        """接口英文名：sort.

        该接口用于通讯录userid排序。

        https://developer.work.weixin.qq.com/document/path/92093

        Args:
            **fields: SortBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 auth_corp_id、user_id_list。

        Returns:
            SortResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/contact/sort",
            json=self._checked_body(SortBody, fields),
            credential="provider",
            result_processor=response_parser(SortResponse),
        )
