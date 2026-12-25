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

        该接口用于在指定父部门下创建部门。

        仅具备通讯录写权限的通讯录同步助手或第三方通讯录应用可调用。

        https://developer.work.weixin.qq.com/document/path/90205

        Args:
            name: 新建部门的名称。
            parent_id: 新部门所属的上级部门 ID。
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                name_en: 英文名称。同一个层级的部门名称不能重复。需要在管理后台开启多语言支持才能生效。
                    长度限制为1~64个字符，字符不能包括:*?"<>｜。
                order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                id: 部门id，32位整型，指定时必须大于1。若不填该参数，将自动生成id。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/department/create",
            identities=("contacts", "third-party"),
            json=self._checked_body(
                CreateRequestBody, {"name": name, "parent_id": parent_id, **fields}
            ),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(id="department_id")
    def delete(self, *, department_id: int) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除没有子部门和成员的非根部门。

        仅具备通讯录写权限的通讯录同步助手或第三方通讯录应用可调用。
        调用方须有目标部门的管理权限。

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
            identities=("contacts", "third-party"),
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
            allow_retry=True,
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
            allow_retry=True,
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    @renamed_keywords(id="department_id")
    def simple_list(self, *, department_id: Optional[int] = None) -> SimpleListResponse:
        """接口英文名：simplelist.

        该接口用于查询指定部门及其子部门的 ID。通讯录同步助手可获取企业全部部门 ID。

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
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            allow_retry=True,
            params=OptionalDepartmentIdParams(department_id=department_id).to_payload(),
            result_processor=response_parser(SimpleListResponse),
        )

    @renamed_keywords(id="department_id")
    def update(
        self, *, department_id: int, **fields: Unpack[UpdateBody]
    ) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新部门。

        仅具备通讯录写权限的通讯录同步助手或第三方通讯录应用可调用。
        调用方须有目标部门的管理权限，移动部门还须有新父部门的管理权限。

        https://developer.work.weixin.qq.com/document/path/90206

        Args:
            department_id: 要操作的通讯录部门 ID。
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                name: 部门名称。长度限制为1~64个UTF-8字符，字符不能包括:*?"<>｜。
                name_en: 英文名称，需要在管理后台开启多语言支持才能生效。长度限制为1~64个字符，字符不能包括:*?"<>｜。
                parent_id: 父部门id，协议字段 parentid。
                order: 在父部门中的次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/department/update",
            identities=("contacts", "third-party"),
            json=self._checked_body(
                UpdateRequestBody, {"department_id": department_id, **fields}
            ),
            result_processor=response_parser(StatusResponse),
        )
