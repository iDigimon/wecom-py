"""企业微信 health 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.responses import response_parser
from ..models.health import (
    GetHealthReportStatBody,
    GetHealthReportStatResponse,
    GetReportAnswerBody,
    GetReportAnswerResponse,
    GetReportJobIdsBody,
    GetReportJobIdsResponse,
    GetReportJobInfoBody,
    GetReportJobInfoResponse,
)
from . import WorkAPI


class HealthAPI(WorkAPI):
    """企业微信 health 资源."""

    def get_health_report_stat(
        self, **fields: Unpack[GetHealthReportStatBody]
    ) -> GetHealthReportStatResponse:
        """接口英文名：get_health_report_stat.

        该接口用于获取健康上报使用统计。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93676

        Args:
            **fields: GetHealthReportStatBody 定义的关键字参数。
                date: 必填。具体某天的使用统计，最长支持获取30天前数据。

        Returns:
            GetHealthReportStatResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/health/get_health_report_stat",
            json=self._checked_body(GetHealthReportStatBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetHealthReportStatResponse),
        )

    def get_report_answer(
        self, **fields: Unpack[GetReportAnswerBody]
    ) -> GetReportAnswerResponse:
        """接口英文名：get_report_answer.

        该接口用于获取用户填写答案。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93679

        Args:
            **fields: GetReportAnswerBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                job_id: 必填。任务ID，协议字段 jobid。
                date: 必填。具体某天任务的填写答案，仅支持获取最近14天数据。
                offset: 数据偏移量。
                limit: 拉取的数据量，最大值100。

        Returns:
            GetReportAnswerResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/health/get_report_answer",
            json=self._checked_body(GetReportAnswerBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetReportAnswerResponse),
        )

    def get_report_job_info(
        self, **fields: Unpack[GetReportJobInfoBody]
    ) -> GetReportJobInfoResponse:
        """接口英文名：get_report_job_info.

        该接口用于获取健康上报任务详情。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93678

        Args:
            **fields: GetReportJobInfoBody 定义的关键字参数。
                job_id: 必填。任务ID，协议字段 jobid。
                date: 必填。具体某天任务详情，仅支持获取最近14天数据。

        Returns:
            GetReportJobInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/health/get_report_job_info",
            json=self._checked_body(GetReportJobInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetReportJobInfoResponse),
        )

    def get_report_job_ids(
        self, **fields: Unpack[GetReportJobIdsBody]
    ) -> GetReportJobIdsResponse:
        """接口英文名：get_report_jobids.

        该接口用于获取健康上报任务ID列表。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93677

        Args:
            **fields: GetReportJobIdsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                offset: 分页，偏移量, 默认为0。
                limit: 分页，预期请求的数据量，默认为100，取值范围 1 ~ 100。

        Returns:
            GetReportJobIdsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/health/get_report_jobids",
            json=wire_body(GetReportJobIdsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetReportJobIdsResponse),
        )
