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
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 parent_id、type。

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
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新部门。

        https://developer.work.weixin.qq.com/document/path/92341

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 id。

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
