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

    def batch_add_job_result(
        self, **fields: Unpack[BatchAddJobResultBody]
    ) -> BatchAddJobResultResponse:
        """接口英文名：batch_add_job_result.

        该接口用于查询分配高级功能账号结果。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99503

        Args:
            **fields: BatchAddJobResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id。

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

    def batch_del_job_result(
        self, **fields: Unpack[BatchDelJobResultBody]
    ) -> BatchDelJobResultResponse:
        """接口英文名：batch_del_job_result.

        该接口用于查询取消高级功能账号结果。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99505

        Args:
            **fields: BatchDelJobResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id。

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
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: SubmitBatchAddJobBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id_list。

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
            **fields: SubmitBatchDelJobBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id_list。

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
