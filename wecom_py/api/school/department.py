"""企业微信 school.department 接口."""

from typing import Optional

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import OptionalDepartmentIdParams
from ...models.school.department import (
    CreateBody,
    CreateResponse,
    ListResponse,
    UpdateBody,
)
from .. import WorkAPI


class DepartmentAPI(WorkAPI):
    """企业微信 school.department 资源."""

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建部门。

        https://developer.work.weixin.qq.com/document/path/92340

        Args:
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                parent_id: 必填。父部门id，32位整型，协议字段 parentid。
                type: 必填。部门类型，32位整型，1表示班级，2表示年级，3表示学段，4表示校区。
                name: 部门名称。长度限制为1~32个字符，字符不能包括-:*?"<>/，*，当设置了入学年份和标准年级时，该参数将被忽略。
                id: 部门id，32位整型，指定时必须大于1。若不填该参数，将自动生成id。
                register_year: 入学年份，32位整型，格式为YYYY，输入范围为1970～2100，仅当部门类型为年级（2）时生效，
                    如果在创建标准年级时不填此参数，则由系统自动计算出入学年份。
                standard_grade: 标准年级，32位整型，仅当部门类型为年级（2）时生效。
                order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                department_admins: 部门管理员列表。每项可传 op、userid、type 等。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/department/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(id="department_id")
    def delete(self, *, department_id: Optional[int] = None) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除部门。

        https://developer.work.weixin.qq.com/document/path/92342

        Args:
            department_id: 要操作的通讯录部门 ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/department/delete",
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(id="department_id")
    def list(self, *, department_id: Optional[int] = None) -> ListResponse:
        """接口英文名：list.

        该接口用于获取部门列表。

        https://developer.work.weixin.qq.com/document/path/92343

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
            "/cgi-bin/school/department/list",
            allow_retry=True,
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新部门。

        https://developer.work.weixin.qq.com/document/path/92341

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                id: 必填。部门id，32位整型，必须大于0。
                name: 部门名称，如果部门为标准年级则忽略该字段。长度限制为1~32个字符，字符不能包括-:*?"<>/，*。
                parent_id: 父部门id，32位整型，协议字段 parentid。
                register_year: 入学年份，32位整型，格式为YYYY，输入范围为1970～2100，仅当部门类型为年级（2）时生效。
                standard_grade: 标准年级，32位整型，仅当部门类型为年级（2）时生效。
                order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                new_id: 修改为新的id。
                department_admins: 部门管理员列表。每项可传 op、userid、type 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/department/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
