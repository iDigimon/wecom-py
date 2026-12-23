"""企业微信 department 接口."""

from typing import Optional

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.department import (
    CreateBody,
    CreateRequestBody,
    CreateResponse,
    GetResponse,
    ListResponse,
    SimpleListResponse,
    UpdateBody,
    UpdateRequestBody,
)
from ..models.query import DepartmentIdParams, OptionalDepartmentIdParams
from . import WorkAPI


class DepartmentAPI(WorkAPI):
    """企业微信 department 资源."""

    @renamed_keywords(parentid="parent_id")
    def create(
        self, *, name: str, parent_id: int, **fields: Unpack[CreateBody]
    ) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建部门。

        https://developer.work.weixin.qq.com/document/path/90205

        Args:
            name: 新建部门的名称。
            parent_id: 新部门所属的上级部门 ID。
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/department/create",
            json=self._checked_body(
                CreateRequestBody, {"name": name, "parent_id": parent_id, **fields}
            ),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(id="department_id")
    def delete(self, *, department_id: int) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除部门。

        https://developer.work.weixin.qq.com/document/path/90207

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
            "/cgi-bin/department/delete",
            params=DepartmentIdParams(department_id=department_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(id="department_id")
    def get(self, *, department_id: int) -> GetResponse:
        """接口英文名：get.

        该接口用于获取单个部门详情。

        https://developer.work.weixin.qq.com/document/path/95351

        Args:
            department_id: 要操作的通讯录部门 ID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/department/get",
            params=DepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    @renamed_keywords(id="department_id")
    def list(self, *, department_id: Optional[int] = None) -> ListResponse:
        """接口英文名：list.

        该接口用于获取部门列表。

        https://developer.work.weixin.qq.com/document/path/90208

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
            "/cgi-bin/department/list",
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    @renamed_keywords(id="department_id")
    def simple_list(self, *, department_id: Optional[int] = None) -> SimpleListResponse:
        """接口英文名：simplelist.

        该接口用于获取子部门ID列表。

        https://developer.work.weixin.qq.com/document/path/95350

        Args:
            department_id: 用于限定查询范围的部门 ID。

        Returns:
            SimpleListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/department/simplelist",
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(SimpleListResponse),
        )

    @renamed_keywords(id="department_id")
    def update(
        self, *, department_id: int, **fields: Unpack[UpdateBody]
    ) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新部门。

        https://developer.work.weixin.qq.com/document/path/90206

        Args:
            department_id: 要操作的通讯录部门 ID。
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/department/update",
            json=self._checked_body(
                UpdateRequestBody, {"department_id": department_id, **fields}
            ),
            result_processor=response_parser(StatusResponse),
        )
