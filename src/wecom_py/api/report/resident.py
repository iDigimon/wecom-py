"""企业微信 report.resident 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.responses import response_parser
from ...models.report.resident import (
    CategoryStatisticBody,
    CategoryStatisticResponse,
    GetCorpStatusBody,
    GetCorpStatusResponse,
    GetGridInfoResponse,
    GetOrderInfoBody,
    GetOrderInfoResponse,
    GetOrderListBody,
    GetOrderListResponse,
    GetUserStatusBody,
    GetUserStatusResponse,
)
from .. import WorkAPI


class ResidentAPI(WorkAPI):
    """企业微信 report.resident 资源."""

    def category_statistic(
        self, **fields: Unpack[CategoryStatisticBody]
    ) -> CategoryStatisticResponse:
        """接口英文名：category_statistic.

        该接口用于获取上报事件分类统计。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93517

        Args:
            **fields: CategoryStatisticBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            CategoryStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/resident/category_statistic",
            json=wire_body(CategoryStatisticBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CategoryStatisticResponse),
        )

    def get_corp_status(
        self, **fields: Unpack[GetCorpStatusBody]
    ) -> GetCorpStatusResponse:
        """接口英文名：get_corp_status.

        该接口用于获取单位居民上报数据统计。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93515

        Args:
            **fields: GetCorpStatusBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetCorpStatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/resident/get_corp_status",
            json=wire_body(GetCorpStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCorpStatusResponse),
        )

    def get_grid_info(self) -> GetGridInfoResponse:
        """接口英文名：get_grid_info.

        该接口用于获取配置的网格及网格负责人。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93514

        Returns:
            GetGridInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/report/resident/get_grid_info",
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetGridInfoResponse),
        )

    def get_order_info(
        self, **fields: Unpack[GetOrderInfoBody]
    ) -> GetOrderInfoResponse:
        """接口英文名：get_order_info.

        该接口用于获取居民上报的事件详情信息。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93519

        Args:
            **fields: GetOrderInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 order_id。

        Returns:
            GetOrderInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/resident/get_order_info",
            json=self._checked_body(GetOrderInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetOrderInfoResponse),
        )

    def get_order_list(
        self, **fields: Unpack[GetOrderListBody]
    ) -> GetOrderListResponse:
        """接口英文名：get_order_list.

        该接口用于获取居民上报事件列表。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93518

        Args:
            **fields: GetOrderListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetOrderListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/resident/get_order_list",
            json=wire_body(GetOrderListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetOrderListResponse),
        )

    def get_user_status(
        self, **fields: Unpack[GetUserStatusBody]
    ) -> GetUserStatusResponse:
        """接口英文名：get_user_status.

        该接口用于获取个人居民上报数据统计。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93516

        Args:
            **fields: GetUserStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id。

        Returns:
            GetUserStatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/report/resident/get_user_status",
            json=self._checked_body(GetUserStatusBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetUserStatusResponse),
        )
