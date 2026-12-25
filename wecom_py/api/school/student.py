"""学生通讯录接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import MemberDepartmentParams, UserIdParams
from ...models.school.student import (
    BatchCreateStudentBody,
    BatchCreateStudentResponse,
    BatchDeleteStudentBody,
    BatchDeleteStudentResponse,
    BatchUpdateStudentBody,
    BatchUpdateStudentResponse,
    CreateStudentBody,
    ListResponse,
    UpdateStudentBody,
)
from .. import WorkAPI


class StudentAPI(WorkAPI):
    """管理学生通讯录."""

    def batch_create_student(
        self, **fields: Unpack[BatchCreateStudentBody]
    ) -> BatchCreateStudentResponse:
        """接口英文名：batch_create_student.

        该接口用于批量创建学生。

        https://developer.work.weixin.qq.com/document/path/92328

        Args:
            **fields: BatchCreateStudentBody 定义的关键字参数。
                students: 必填。学生列表，每次最多100个学生。每项须含 student_userid。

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

    def batch_delete_student(
        self, **fields: Unpack[BatchDeleteStudentBody]
    ) -> BatchDeleteStudentResponse:
        """接口英文名：batch_delete_student.

        该接口用于批量删除学生。

        https://developer.work.weixin.qq.com/document/path/92329

        Args:
            **fields: BatchDeleteStudentBody 定义的关键字参数。
                user_id_list: 必填。学生的userid列表，每次最多100个，协议字段 useridlist。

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

    def batch_update_student(
        self, **fields: Unpack[BatchUpdateStudentBody]
    ) -> BatchUpdateStudentResponse:
        """接口英文名：batch_update_student.

        该接口用于批量更新学生。

        https://developer.work.weixin.qq.com/document/path/92330

        Args:
            **fields: BatchUpdateStudentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                students: 学生列表，每次最多100个。每项须含 student_userid。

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

    def create_student(self, **fields: Unpack[CreateStudentBody]) -> StatusResponse:
        """接口英文名：create_student.

        该接口用于创建学生。

        https://developer.work.weixin.qq.com/document/path/92325

        Args:
            **fields: CreateStudentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                student_user_id: 必填。学生UserID。学校内必须唯一，可以与企业通讯录内成员UserID相同。
                    不区分大小写，长度为1~64个字节。
                    只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 student_userid。
                name: 必填。学生姓名，长度为1~32个字符。
                department: 必填。学生所在的班级id列表,不超过20个。
                mobile: 学生手机号。
                to_invite: 是否发起邀请，默认为true，仅验证的学校才能发起邀请。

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
            allow_retry=True,
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    def update_student(self, **fields: Unpack[UpdateStudentBody]) -> StatusResponse:
        """接口英文名：update_student.

        该接口用于更新学生。

        https://developer.work.weixin.qq.com/document/path/92327

        Args:
            **fields: UpdateStudentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                student_user_id: 必填。学生UserID。学校内必须唯一。不区分大小写，长度为1~64个字节。
                    只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 student_userid。
                mobile: 学生手机号。
                new_student_user_id: 要变更的学生UserID,不能与已存在的UserID相同。
                    每个学生仅能修改一次，协议字段 new_student_userid。
                name: 学生姓名，长度为1~32个字符。
                department: 学生所在的班级id列表,不超过20个。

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
