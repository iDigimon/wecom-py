"""企业微信 service.batch 接口."""

from typing_extensions import Unpack

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import BoundedJobIdParams
from ...models.service.batch import (
    GetResultResponse,
    UserIdToOpenUserIdBody,
    UserIdToOpenUserIdResponse,
)
from .. import WorkAPI


class BatchAPI(WorkAPI):
    """企业微信 service.batch 资源."""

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
            params=BoundedJobIdParams(job_id=job_id).to_payload(),
            credential="provider",
            result_processor=response_parser(GetResultResponse),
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
