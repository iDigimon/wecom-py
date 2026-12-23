"""企业微信 export 接口."""

from typing_extensions import Unpack

from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.export import (
    DepartmentBody,
    DepartmentResponse,
    GetResultResponse,
    SimpleUserBody,
    SimpleUserResponse,
    TagUserBody,
    TagUserResponse,
    UserBody,
    UserResponse,
)
from ..models.query import JobIdParams
from . import WorkAPI


class ExportAPI(WorkAPI):
    """企业微信 export 资源."""

    def department(self, **fields: Unpack[DepartmentBody]) -> DepartmentResponse:
        """接口英文名：department.

        该接口用于导出部门。

        https://developer.work.weixin.qq.com/document/path/94852

        Args:
            **fields: DepartmentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 encoding_aes_key。

        Returns:
            DepartmentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/export/department",
            json=self._checked_body(DepartmentBody, fields),
            result_processor=response_parser(DepartmentResponse),
        )

    @renamed_keywords(jobid="job_id")
    def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：get_result.

        该接口用于获取导出结果。

        https://developer.work.weixin.qq.com/document/path/94854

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
            "/cgi-bin/export/get_result",
            params=JobIdParams(job_id=job_id).to_payload(),
            result_processor=self._downloads(response_parser(GetResultResponse), "url"),
        )

    def simple_user(self, **fields: Unpack[SimpleUserBody]) -> SimpleUserResponse:
        """接口英文名：simple_user.

        该接口用于导出成员。

        https://developer.work.weixin.qq.com/document/path/94849

        Args:
            **fields: SimpleUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 encoding_aes_key。

        Returns:
            SimpleUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/export/simple_user",
            json=self._checked_body(SimpleUserBody, fields),
            result_processor=response_parser(SimpleUserResponse),
        )

    def tag_user(self, **fields: Unpack[TagUserBody]) -> TagUserResponse:
        """接口英文名：taguser.

        该接口用于导出标签成员。

        https://developer.work.weixin.qq.com/document/path/94853

        Args:
            **fields: TagUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 tag_id、encoding_aes_key。

        Returns:
            TagUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/export/taguser",
            json=self._checked_body(TagUserBody, fields),
            result_processor=response_parser(TagUserResponse),
        )

    def user(self, **fields: Unpack[UserBody]) -> UserResponse:
        """接口英文名：user.

        该接口用于导出成员详情。

        https://developer.work.weixin.qq.com/document/path/94851

        Args:
            **fields: UserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 encoding_aes_key。

        Returns:
            UserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/export/user",
            json=self._checked_body(UserBody, fields),
            result_processor=response_parser(UserResponse),
        )
