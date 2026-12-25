"""通讯录导出任务接口."""

from typing_extensions import Unpack

from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.contact_export import (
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


class ContactExportAPI(WorkAPI):
    """管理通讯录导出任务."""

    def export_department(self, **fields: Unpack[DepartmentBody]) -> DepartmentResponse:
        """接口英文名：department.

        该接口用于导出部门。

        https://developer.work.weixin.qq.com/document/path/94852

        Args:
            **fields: DepartmentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                encoding_aes_key: 必填。保护通讯录导出文件的密钥，协议字段 encoding_aeskey。
                block_size: 每块数据的部门数，支持范围[10^4^,10^6^]，默认值为10^6^。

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

    def export_simple_user(
        self, **fields: Unpack[SimpleUserBody]
    ) -> SimpleUserResponse:
        """接口英文名：simple_user.

        该接口用于导出成员。

        https://developer.work.weixin.qq.com/document/path/94849

        Args:
            **fields: SimpleUserBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                encoding_aes_key: 必填。保护通讯录导出文件的密钥，协议字段 encoding_aeskey。
                block_size: 每块数据的人员数，支持范围[10^4^,10^6^]，默认值为10^6^。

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

    def export_tag_user(self, **fields: Unpack[TagUserBody]) -> TagUserResponse:
        """接口英文名：taguser.

        该接口用于导出标签成员。

        https://developer.work.weixin.qq.com/document/path/94853

        Args:
            **fields: TagUserBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 必填。需要导出的标签，协议字段 tagid。
                encoding_aes_key: 必填。保护通讯录导出文件的密钥，协议字段 encoding_aeskey。
                block_size: 每块数据的人员数和部门数之和，支持范围[10^4^,10^6^]，默认值为10^6^。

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

    def export_user(self, **fields: Unpack[UserBody]) -> UserResponse:
        """接口英文名：user.

        该接口用于导出成员详情。

        https://developer.work.weixin.qq.com/document/path/94851

        Args:
            **fields: UserBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                encoding_aes_key: 必填。保护通讯录导出文件的密钥，协议字段 encoding_aeskey。
                block_size: 每块数据的人员数，支持范围[10^4^,10^6^]，默认值为10^6^。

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
            allow_retry=True,
            params=JobIdParams(job_id=job_id).to_payload(),
            result_processor=self._downloads(response_parser(GetResultResponse), "url"),
        )
