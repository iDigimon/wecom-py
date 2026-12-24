"""企业微信 security.vip 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.responses import response_parser
from ...models.security.vip import (
    BatchAddJobResultBody,
    BatchAddJobResultResponse,
    BatchDelJobResultBody,
    BatchDelJobResultResponse,
    ListBody,
    ListResponse,
    SubmitBatchAddJobBody,
    SubmitBatchAddJobResponse,
    SubmitBatchDelJobBody,
    SubmitBatchDelJobResponse,
)
from .. import WorkAPI


class VipAPI(WorkAPI):
    """企业微信 security.vip 资源."""

    def get_batch_add_job_result(
        self, **fields: Unpack[BatchAddJobResultBody]
    ) -> BatchAddJobResultResponse:
        """接口英文名：batch_add_job_result.

        该接口用于查询分配高级功能账号结果。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99503

        Args:
            **fields: BatchAddJobResultBody 定义的关键字参数。
                job_id: 必填。批量分配高级功能的任务id，协议字段 jobid。

        Returns:
            BatchAddJobResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/vip/batch_add_job_result",
            json=self._checked_body(BatchAddJobResultBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BatchAddJobResultResponse),
        )

    def get_batch_del_job_result(
        self, **fields: Unpack[BatchDelJobResultBody]
    ) -> BatchDelJobResultResponse:
        """接口英文名：batch_del_job_result.

        该接口用于查询取消高级功能账号结果。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99505

        Args:
            **fields: BatchDelJobResultBody 定义的关键字参数。
                job_id: 必填。批量取消高级功能的任务id，协议字段 jobid。

        Returns:
            BatchDelJobResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/vip/batch_del_job_result",
            json=self._checked_body(BatchDelJobResultBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BatchDelJobResultResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取高级功能账号列表。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99506

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 每页记录数。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/vip/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    def submit_batch_add_job(
        self, **fields: Unpack[SubmitBatchAddJobBody]
    ) -> SubmitBatchAddJobResponse:
        """接口英文名：submit_batch_add_job.

        该接口用于提交批量分配安全高级功能账号的任务。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99503

        Args:
            **fields: SubmitBatchAddJobBody 定义的关键字参数。
                user_id_list: 必填。要分配高级功能的企业成员userid列表，单次操作最大限制100个，协议字段 userid_list。

        Returns:
            SubmitBatchAddJobResponse 对象，job_id 标识已受理的任务。用 batch_add_job_result 查询处理结果。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/vip/submit_batch_add_job",
            json=self._checked_body(SubmitBatchAddJobBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SubmitBatchAddJobResponse),
        )

    def submit_batch_del_job(
        self, **fields: Unpack[SubmitBatchDelJobBody]
    ) -> SubmitBatchDelJobResponse:
        """接口英文名：submit_batch_del_job.

        该接口用于提交批量取消安全高级功能账号的任务。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99505

        Args:
            **fields: SubmitBatchDelJobBody 定义的关键字参数。
                user_id_list: 必填。要撤销分配高级功能的企业成员userid列表，单次操作最多限制100个，协议字段 userid_list。

        Returns:
            SubmitBatchDelJobResponse 对象，job_id 标识已受理的任务。用 batch_del_job_result 查询处理结果。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/vip/submit_batch_del_job",
            json=self._checked_body(SubmitBatchDelJobBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SubmitBatchDelJobResponse),
        )
