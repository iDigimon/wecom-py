"""收集表及其答卷接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.we_doc.form import (
    CreateFormBody,
    CreateFormResponse,
    GetFormAnswerBody,
    GetFormAnswerResponse,
    GetFormInfoBody,
    GetFormInfoResponse,
    GetFormStatisticBody,
    GetFormStatisticResponse,
    ModifyFormBody,
)
from .. import WorkAPI


class FormAPI(WorkAPI):
    """管理收集表及其答卷."""

    def create_form(self, **fields: Unpack[CreateFormBody]) -> CreateFormResponse:
        """接口英文名：create_form.

        该接口用于创建收集表。

        https://developer.work.weixin.qq.com/document/path/97462

        Args:
            **fields: CreateFormBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                form_info: 必填。收集表信息。可传 form_title、form_desc、form_header 等。
                space_id: 空间spaceid，协议字段 spaceid。
                father_id: 父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。

        Returns:
            CreateFormResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/create_form",
            json=self._checked_body(CreateFormBody, fields),
            result_processor=response_parser(CreateFormResponse),
        )

    def get_form_answer(
        self, **fields: Unpack[GetFormAnswerBody]
    ) -> GetFormAnswerResponse:
        """接口英文名：get_form_answer.

        该接口用于读取收集表答案。

        https://developer.work.weixin.qq.com/document/path/97819

        Args:
            **fields: GetFormAnswerBody 定义的关键字参数。
                repeated_id: 必填。操作的收集表周期id。
                answer_ids: 必填。需要拉取的答案列表，批次大小最大100。

        Returns:
            GetFormAnswerResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/get_form_answer",
            json=self._checked_body(GetFormAnswerBody, fields),
            result_processor=response_parser(GetFormAnswerResponse),
        )

    def get_form_info(self, **fields: Unpack[GetFormInfoBody]) -> GetFormInfoResponse:
        """接口英文名：get_form_info.

        该接口用于获取收集表信息。

        https://developer.work.weixin.qq.com/document/path/97817

        Args:
            **fields: GetFormInfoBody 定义的关键字参数。
                form_id: 必填。操作的收集表ID，协议字段 formid。

        Returns:
            GetFormInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/get_form_info",
            json=self._checked_body(GetFormInfoBody, fields),
            result_processor=response_parser(GetFormInfoResponse),
        )

    def get_form_statistic(
        self, **fields: Unpack[GetFormStatisticBody]
    ) -> GetFormStatisticResponse:
        """接口英文名：get_form_statistic.

        该接口用于收集表的统计信息查询。

        req_type 为 2 时，须同时提供 start_time 和 end_time。

        https://developer.work.weixin.qq.com/document/path/97818

        Args:
            **fields: GetFormStatisticBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                repeated_id: 必填。操作的收集表的repeated_id,来源于get_form_info的返回。
                req_type: 必填。请求类型 1:只获取统计结果 2:获取已提交列表 3:获取未提交列表。
                start_time: 仅 req_type 为 2 时与 end_time 一起传入，从起始日期的零时开始筛选。
                end_time: 仅 req_type 为 2 时与 start_time 一起传入，筛选至结束日期的 23:59:59。
                limit: 分页拉取时批次大小，最大10000。
                cursor: 分页拉取的游标，首次不传。

        Returns:
            GetFormStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/get_form_statistic",
            json=self._checked_body(
                GetFormStatisticBody,
                fields,
                required=("start_time", "end_time")
                if fields.get("req_type") == 2
                else (),
            ),
            result_processor=response_parser(GetFormStatisticResponse),
        )

    def modify_form(self, **fields: Unpack[ModifyFormBody]) -> StatusResponse:
        """接口英文名：modify_form.

        该接口用于编辑收集表。

        https://developer.work.weixin.qq.com/document/path/97816

        Args:
            **fields: ModifyFormBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                oper: 必填。操作类型。1：全量修改问题；2：全量修改设置。
                form_id: 必填。收集表id，协议字段 formid。
                form_info: 收集表配置。可传 form_title、form_desc、form_header 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/modify_form",
            json=self._checked_body(ModifyFormBody, fields),
            result_processor=response_parser(StatusResponse),
        )
