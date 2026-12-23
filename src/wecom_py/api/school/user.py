"""企业微信 school.user 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import MemberDepartmentParams, UserIdParams
from ...models.school.user import (
    BatchCreateParentBody,
    BatchCreateParentResponse,
    BatchCreateStudentBody,
    BatchCreateStudentResponse,
    BatchDeleteParentBody,
    BatchDeleteParentResponse,
    BatchDeleteStudentBody,
    BatchDeleteStudentResponse,
    BatchUpdateParentBody,
    BatchUpdateParentResponse,
    BatchUpdateStudentBody,
    BatchUpdateStudentResponse,
    CreateParentBody,
    CreateStudentBody,
    GetHealthQrCodeBody,
    GetHealthQrCodeResponse,
    GetResponse,
    GetTeacherCustomizeHealthInfoBody,
    GetTeacherCustomizeHealthInfoResponse,
    ListParentResponse,
    ListResponse,
    UpdateParentBody,
    UpdateStudentBody,
)
from .. import WorkAPI


class UserAPI(WorkAPI):
    """企业微信 school.user 资源."""

    def batch_create_parent(
        self, **fields: Unpack[BatchCreateParentBody]
    ) -> BatchCreateParentResponse:
        """接口英文名：batch_create_parent.

        该接口用于批量创建家长。

        https://developer.work.weixin.qq.com/document/path/92334

        Args:
            **fields: BatchCreateParentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 parents。

        Returns:
            BatchCreateParentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/batch_create_parent",
            json=self._checked_body(BatchCreateParentBody, fields),
            result_processor=response_parser(BatchCreateParentResponse),
        )

    def batch_create_student(
        self, **fields: Unpack[BatchCreateStudentBody]
    ) -> BatchCreateStudentResponse:
        """接口英文名：batch_create_student.

        该接口用于批量创建学生。

        https://developer.work.weixin.qq.com/document/path/92328

        Args:
            **fields: BatchCreateStudentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 students。

        Returns:
            BatchCreateStudentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/batch_create_student",
            json=self._checked_body(BatchCreateStudentBody, fields),
            result_processor=response_parser(BatchCreateStudentResponse),
        )

    def batch_delete_parent(
        self, **fields: Unpack[BatchDeleteParentBody]
    ) -> BatchDeleteParentResponse:
        """接口英文名：batch_delete_parent.

        该接口用于批量删除家长。

        https://developer.work.weixin.qq.com/document/path/92335

        Args:
            **fields: BatchDeleteParentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id_list。

        Returns:
            BatchDeleteParentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/batch_delete_parent",
            json=self._checked_body(BatchDeleteParentBody, fields),
            result_processor=response_parser(BatchDeleteParentResponse),
        )

    def batch_delete_student(
        self, **fields: Unpack[BatchDeleteStudentBody]
    ) -> BatchDeleteStudentResponse:
        """接口英文名：batch_delete_student.

        该接口用于批量删除学生。

        https://developer.work.weixin.qq.com/document/path/92329

        Args:
            **fields: BatchDeleteStudentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id_list。

        Returns:
            BatchDeleteStudentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/batch_delete_student",
            json=self._checked_body(BatchDeleteStudentBody, fields),
            result_processor=response_parser(BatchDeleteStudentResponse),
        )

    def batch_update_parent(
        self, **fields: Unpack[BatchUpdateParentBody]
    ) -> BatchUpdateParentResponse:
        """接口英文名：batch_update_parent.

        该接口用于批量更新家长。

        https://developer.work.weixin.qq.com/document/path/92336

        Args:
            **fields: BatchUpdateParentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 parents。

        Returns:
            BatchUpdateParentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/batch_update_parent",
            json=self._checked_body(BatchUpdateParentBody, fields),
            result_processor=response_parser(BatchUpdateParentResponse),
        )

    def batch_update_student(
        self, **fields: Unpack[BatchUpdateStudentBody]
    ) -> BatchUpdateStudentResponse:
        """接口英文名：batch_update_student.

        该接口用于批量更新学生。

        https://developer.work.weixin.qq.com/document/path/92330

        Args:
            **fields: BatchUpdateStudentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 students。

        Returns:
            BatchUpdateStudentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/batch_update_student",
            json=self._checked_body(BatchUpdateStudentBody, fields),
            result_processor=response_parser(BatchUpdateStudentResponse),
        )

    def create_parent(self, **fields: Unpack[CreateParentBody]) -> StatusResponse:
        """接口英文名：create_parent.

        该接口用于创建家长。

        https://developer.work.weixin.qq.com/document/path/92331

        Args:
            **fields: CreateParentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 parent_user_id、mobile、children。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/create_parent",
            json=self._checked_body(CreateParentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def create_student(self, **fields: Unpack[CreateStudentBody]) -> StatusResponse:
        """接口英文名：create_student.

        该接口用于创建学生。

        https://developer.work.weixin.qq.com/document/path/92325

        Args:
            **fields: CreateStudentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 student_user_id、name、department。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/create_student",
            json=self._checked_body(CreateStudentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    def delete_parent(self, *, user_id: str) -> StatusResponse:
        """接口英文名：delete_parent.

        该接口用于删除家长。

        https://developer.work.weixin.qq.com/document/path/92332

        Args:
            user_id: 待删除家长的 UserID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/user/delete_parent",
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    def delete_student(self, *, user_id: str) -> StatusResponse:
        """接口英文名：delete_student.

        该接口用于删除学生。

        https://developer.work.weixin.qq.com/document/path/92326

        Args:
            user_id: 待删除学生的 UserID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/user/delete_student",
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    def get(self, *, user_id: str) -> GetResponse:
        """接口英文名：get.

        该接口用于读取学生或家长。

        https://developer.work.weixin.qq.com/document/path/92337

        Args:
            user_id: 要查询的学生或家长的 UserID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/user/get",
            params=UserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_health_qr_code(
        self, **fields: Unpack[GetHealthQrCodeBody]
    ) -> GetHealthQrCodeResponse:
        """接口英文名：get_health_qrcode.

        该接口用于获取企业成员健康码。

        https://developer.work.weixin.qq.com/document/path/96794

        Args:
            **fields: GetHealthQrCodeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 type、user_ids。

        Returns:
            GetHealthQrCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/get_health_qrcode",
            json=self._checked_body(GetHealthQrCodeBody, fields),
            result_processor=response_parser(GetHealthQrCodeResponse),
        )

    def get_teacher_customize_health_info(
        self, **fields: Unpack[GetTeacherCustomizeHealthInfoBody]
    ) -> GetTeacherCustomizeHealthInfoResponse:
        """接口英文名：get_teacher_customize_health_info.

        该接口用于获取企业成员健康信息。

        https://developer.work.weixin.qq.com/document/path/96793

        Args:
            **fields: GetTeacherCustomizeHealthInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 date。

        Returns:
            GetTeacherCustomizeHealthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/get_teacher_customize_health_info",
            json=self._checked_body(GetTeacherCustomizeHealthInfoBody, fields),
            result_processor=response_parser(GetTeacherCustomizeHealthInfoResponse),
        )

    def list(self, *, department_id: int) -> ListResponse:
        """接口英文名：list.

        该接口用于获取部门学生详情。

        https://developer.work.weixin.qq.com/document/path/92338

        Args:
            department_id: 用于限定查询范围的部门 ID。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/user/list",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    def list_parent(self, *, department_id: int) -> ListParentResponse:
        """接口英文名：list_parent.

        该接口用于获取部门家长详情。

        https://developer.work.weixin.qq.com/document/path/92446

        Args:
            department_id: 用于限定查询范围的部门 ID。

        Returns:
            ListParentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/user/list_parent",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListParentResponse),
        )

    def update_parent(self, **fields: Unpack[UpdateParentBody]) -> StatusResponse:
        """接口英文名：update_parent.

        该接口用于更新家长。

        https://developer.work.weixin.qq.com/document/path/92333

        Args:
            **fields: UpdateParentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 parent_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/update_parent",
            json=self._checked_body(UpdateParentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_student(self, **fields: Unpack[UpdateStudentBody]) -> StatusResponse:
        """接口英文名：update_student.

        该接口用于更新学生。

        https://developer.work.weixin.qq.com/document/path/92327

        Args:
            **fields: UpdateStudentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 student_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/update_student",
            json=self._checked_body(UpdateStudentBody, fields),
            result_processor=response_parser(StatusResponse),
        )
