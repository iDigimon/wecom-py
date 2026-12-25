"""服务商通讯录与标识转换接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import BoundedJobIdParams
from ...models.service.contact import (
    BatchSearchBody,
    BatchSearchResponse,
    CorpIdToOpenCorpIdBody,
    CorpIdToOpenCorpIdResponse,
    FinishOpenIdMigrationBody,
    GetResultResponse,
    IdTranslateBody,
    IdTranslateResponse,
    SearchBody,
    SearchResponse,
    SortBody,
    SortResponse,
    UserIdToOpenUserIdBody,
    UserIdToOpenUserIdResponse,
    _check_output_file,
)
from .. import WorkAPI


class ContactAPI(WorkAPI):
    """检索服务商通讯录并转换企业与成员标识."""

    def batch_search(self, **fields: Unpack[BatchSearchBody]) -> BatchSearchResponse:
        """接口英文名：batchsearch.

        该接口用于通讯录批量搜索。

        https://developer.work.weixin.qq.com/document/path/91844

        Args:
            **fields: BatchSearchBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                auth_corp_id: 必填。查询的企业corpid，协议字段 auth_corpid。
                query_request_list: 必填。搜索请求列表,每次搜索列表数量不超过50。
                    每项可传 query_word、query_type、query_range 等。
                agent_id: 企业应用标识，协议字段 agentid。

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

    @renamed_keywords(jobid="job_id")
    def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：getresult.

        该接口用于获取异步任务结果。

        https://developer.work.weixin.qq.com/document/path/91882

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
            "/cgi-bin/service/batch/getresult",
            allow_retry=True,
            params=BoundedJobIdParams(job_id=job_id).to_payload(),
            credential="provider",
            result_processor=response_parser(GetResultResponse),
        )

    def id_translate(self, **fields: Unpack[IdTranslateBody]) -> IdTranslateResponse:
        """接口英文名：id_translate.

        该接口用于异步通讯录id转译。

        转译多个文件时须提供 output_file_name。

        https://developer.work.weixin.qq.com/document/path/91846

        Args:
            **fields: IdTranslateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                auth_corp_id: 必填。授权企业corpid，协议字段 auth_corpid。
                media_id_list: 必填。需要转译的文件的media_id列表，只支持后缀名为xls/xlsx、doc/docx、csv、
                    txt的文件。csv/txt 必须为 UTF-8 编码，不超过20个文件。
                output_file_name: 转换结果文件名。
                output_file_format: 转换结果文件格式。

        Returns:
            IdTranslateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/contact/id_translate",
            json=self._checked_body(
                IdTranslateBody,
                fields,
                check=_check_output_file,
            ),
            credential="provider",
            result_processor=response_parser(IdTranslateResponse),
        )

    def search(self, **fields: Unpack[SearchBody]) -> SearchResponse:
        """接口英文名：search.

        该接口用于通讯录单个搜索。

        https://developer.work.weixin.qq.com/document/path/91844

        Args:
            **fields: SearchBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                auth_corp_id: 必填。查询的企业corpid，协议字段 auth_corpid。
                query_word: 必填。搜索关键词。当查询用户时应为用户名称、名称拼音或者英文名；当查询部门时应为部门名称或者部门名称拼音。
                    最长64个utf8字。
                query_type: 查询类型 1：查询用户，返回用户userid列表 2：查询部门，返回部门id列表。
                    不填该字段或者填0代表同时查询部门跟用户。
                query_range: 查询范围，仅查询类型包含用户时有效。
                    0：只查询在职用户 1：同时查询在职和离职用户（离职用户仅当离职前有激活企业微信才可以被搜到）。
                agent_id: 企业应用标识，协议字段 agentid。
                limit: 查询返回的最大数量，默认为50，最多为200，查询返回的数量可能小于limit指定的值。
                    limit会分别控制在职数据和离职数据的数量。
                full_match_field: 精确匹配的字段，1 匹配用户名称或部门名称，2 匹配用户英文名。省略时模糊匹配。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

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
            **fields: SortBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                auth_corp_id: 必填。查询的企业corpid，协议字段 auth_corpid。
                user_id_list: 必填。要排序的userid列表，最多支持1000个，协议字段 useridlist。
                sort_options: 排序选项列表。如果指定多个，将根据优先级排序。
                    如示例参数，先根据姓名拼音降序排列，如果姓名拼音相同，再根据别名升序排列。每项可传 sort_field、sort_type。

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

    def user_id_to_open_user_id(
        self, **fields: Unpack[UserIdToOpenUserIdBody]
    ) -> UserIdToOpenUserIdResponse:
        """接口英文名：userid_to_openuserid.

        该接口用于批量将成员 userid 转为服务商的 open_userid。

        https://developer.work.weixin.qq.com/document/path/97062

        Args:
            **fields: UserIdToOpenUserIdBody 定义的关键字参数。
                open_user_id_list: 必填。该服务商主体下的密文userid，协议字段 open_userid_list。
                source_bot_id: 必填。企业智能机器人ID，协议字段 source_botid。

        Returns:
            UserIdToOpenUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/batch/userid_to_openuserid",
            json=self._checked_body(UserIdToOpenUserIdBody, fields),
            credential="provider",
            result_processor=response_parser(UserIdToOpenUserIdResponse),
        )
