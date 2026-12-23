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
            **fields: AddBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 grid_name、grid_parent_id、grid_admin。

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

        https://developer.work.weixin.qq.com/document/path/94536

        Args:
            **fields: AddCataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 category_name、level。

        Returns:
            AddCataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/add_cata",
            json=self._checked_body(AddCataBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(AddCataResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除网格。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/94480

        Args:
            **fields: DeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 grid_id。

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
            **fields: DeleteCataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 category_id。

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
            **fields: GetUserGridInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id。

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
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: 按协议拼写传入的额外 JSON 业务字段。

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
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 grid_id、grid_name、grid_parent_id、grid_admin。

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

        https://developer.work.weixin.qq.com/document/path/94537

        Args:
            **fields: UpdateCataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 category_id、category_name、level。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/grid/update_cata",
            json=self._checked_body(UpdateCataBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )
