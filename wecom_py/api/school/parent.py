"""家长通讯录接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import MemberDepartmentParams, UserIdParams
from ...models.school.parent import (
    BatchCreateParentBody,
    BatchCreateParentResponse,
    BatchDeleteParentBody,
    BatchDeleteParentResponse,
    BatchUpdateParentBody,
    BatchUpdateParentResponse,
    CreateParentBody,
    ListParentResponse,
    UpdateParentBody,
)
from .. import WorkAPI


class ParentAPI(WorkAPI):
    """管理家长通讯录."""

    def batch_create_parent(
        self, **fields: Unpack[BatchCreateParentBody]
    ) -> BatchCreateParentResponse:
        """接口英文名：batch_create_parent.

        该接口用于批量创建家长。

        https://developer.work.weixin.qq.com/document/path/92334

        Args:
            **fields: BatchCreateParentBody 定义的关键字参数。
                parents: 必填。家长列表，每次最多100个。每项须含 parent_userid。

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

    def batch_delete_parent(
        self, **fields: Unpack[BatchDeleteParentBody]
    ) -> BatchDeleteParentResponse:
        """接口英文名：batch_delete_parent.

        该接口用于批量删除家长。

        https://developer.work.weixin.qq.com/document/path/92335

        Args:
            **fields: BatchDeleteParentBody 定义的关键字参数。
                user_id_list: 必填。家长的userid列表，每次最多100个，协议字段 useridlist。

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

    def batch_update_parent(
        self, **fields: Unpack[BatchUpdateParentBody]
    ) -> BatchUpdateParentResponse:
        """接口英文名：batch_update_parent.

        该接口用于批量更新家长。

        https://developer.work.weixin.qq.com/document/path/92336

        Args:
            **fields: BatchUpdateParentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                parents: 家长列表，每次最多100个。每项须含 parent_userid。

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

    def create_parent(self, **fields: Unpack[CreateParentBody]) -> StatusResponse:
        """接口英文名：create_parent.

        该接口用于创建家长。

        https://developer.work.weixin.qq.com/document/path/92331

        Args:
            **fields: CreateParentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                parent_user_id: 必填。家长UserID。学校内必须唯一，可以与企业通讯录内成员UserID相同。
                    不区分大小写，长度为1~64个字节。
                    只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 parent_userid。
                mobile: 必填。家长手机号。
                children: 必填。家长的孩子列表，最多10。每项须含 student_userid。
                to_invite: 是否发起邀请，默认为true，仅验证的学校才能发起邀请。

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
            allow_retry=True,
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListParentResponse),
        )

    def update_parent(self, **fields: Unpack[UpdateParentBody]) -> StatusResponse:
        """接口英文名：update_parent.

        该接口用于更新家长。

        https://developer.work.weixin.qq.com/document/path/92333

        Args:
            **fields: UpdateParentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                parent_user_id: 必填。家长UserID。学校内必须唯一。不区分大小写，长度为1~64个字节。
                    只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 parent_userid。
                new_parent_user_id: 更新的家长UserID。不能与已经存在的家长UserID相同。
                    每个家长仅能更新一次，协议字段 new_parent_userid。
                mobile: 家长手机号。
                children: 家长的孩子列表，该字段是全量更新，如果孩子列表为空则忽略该字段，最多10个。每项须含 student_userid。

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
