"""企业微信 report.grid 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.responses import response_parser
from ...models.report.grid import (
    AddBody,
    AddCataBody,
    AddCataResponse,
    AddResponse,
    DeleteBody,
    DeleteCataBody,
    GetUserGridInfoBody,
    GetUserGridInfoResponse,
    ListBody,
    ListCataResponse,
    ListResponse,
    UpdateBody,
    UpdateCataBody,
    UpdateResponse,
)
from .. import WorkAPI


class GridAPI(WorkAPI):
    """企业微信 report.grid 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加网格。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94478

        Args:
            **fields: AddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                grid_name: 必填。网格名称，不能超过30个字，同一个目标网格下，不能存在同名的同级子网格。
                grid_parent_id: 必填。父节点的id，网格结构层级最多支持10层。
                grid_admin: 必填。网格「负责人」userid列表，每个网格至少1个，最多20个负责人。
                grid_member: 该节点的成员userid列表，不能超过100个，同一个成员最多能成功10个网格的管理员。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/add",
            json=self._checked_body(AddBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(AddResponse),
        )

    def add_cata(self, **fields: Unpack[AddCataBody]) -> AddCataResponse:
        """接口英文名：add_cata.

        该接口用于添加事件类别。

        第三方应用暂不支持此接口。

        level 为 2 时须提供 parent_category_id。

        https://developer.work.weixin.qq.com/document/path/94536

        Args:
            **fields: AddCataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                category_name: 必填。分类名称，不能超过30个字,同一一级分类下的二级分类名字不能一样。
                level: 必填。分类层级，这里只能传1或者2。
                parent_category_id: 所属的一级分类的id，level为2的话必传。

        Returns:
            AddCataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/add_cata",
            json=self._checked_body(
                AddCataBody,
                fields,
                any_of=("parent_category_id",) if fields.get("level") == 2 else (),
            ),
            unsupported=("third-party",),
            result_processor=response_parser(AddCataResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除网格。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94480

        Args:
            **fields: DeleteBody 定义的关键字参数。
                grid_id: 必填。网格id，根节点可以填空。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/delete",
            json=self._checked_body(DeleteBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    def delete_cata(self, **fields: Unpack[DeleteCataBody]) -> StatusResponse:
        """接口英文名：delete_cata.

        该接口用于删除事件类别。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94538

        Args:
            **fields: DeleteCataBody 定义的关键字参数。
                category_id: 必填。分类id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/delete_cata",
            json=self._checked_body(DeleteCataBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    def get_user_grid_info(
        self, **fields: Unpack[GetUserGridInfoBody]
    ) -> GetUserGridInfoResponse:
        """接口英文名：get_user_grid_info.

        该接口用于获取用户负责及参与的网格列表。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94482

        Args:
            **fields: GetUserGridInfoBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。

        Returns:
            GetUserGridInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/get_user_grid_info",
            json=self._checked_body(GetUserGridInfoBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(GetUserGridInfoResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取网格列表。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94481

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                grid_id: 网格id，不填则表示拉取根节点及其儿子节点。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    def list_cata(self, **fields: JSONValue) -> ListCataResponse:
        """接口英文名：list_cata.

        该接口用于获取事件类别列表。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94540

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            ListCataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/list_cata",
            json=validate_json_object(fields),
            unsupported=("third-party",),
            result_processor=response_parser(ListCataResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于编辑网格。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94479

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                grid_id: 必填。网格id。
                grid_name: 必填。网格名称，不能超过30个字，同一个目标网格下，不能存在同名的同级子网格。
                grid_parent_id: 必填。父节点的id，网格结构层级最多支持10层。
                grid_admin: 必填。网格「负责人」userid列表，每个网格至少1个，最多20个负责人。
                grid_member: 该节点的成员userid列表，不能超过100个，同一个成员最多能成功10个网格的管理员 ，为空则表示清空所有的成员。

        Returns:
            UpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/update",
            json=self._checked_body(UpdateBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(UpdateResponse),
        )

    def update_cata(self, **fields: Unpack[UpdateCataBody]) -> StatusResponse:
        """接口英文名：update_cata.

        该接口用于修改事件类别。

        第三方应用暂不支持此接口。

        level 为 2 时须提供 parent_category_id。

        https://developer.work.weixin.qq.com/document/path/94537

        Args:
            **fields: UpdateCataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                category_id: 必填。分类id。
                category_name: 必填。分类名称，不能超过30个字,同一一级分类下的二级分类名字不能一样。
                level: 必填。分类层级，这里只能传1或者2。
                parent_category_id: 所属的一级分类的id，level为2的话必传。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/update_cata",
            json=self._checked_body(
                UpdateCataBody,
                fields,
                any_of=("parent_category_id",) if fields.get("level") == 2 else (),
            ),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )
