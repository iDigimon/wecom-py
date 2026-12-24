"""企业微信 service.customer_acquisition 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.service.customer_acquisition import (
    GetBillListBody,
    GetBillListResponse,
)
from .. import WorkAPI


class CustomerAcquisitionAPI(WorkAPI):
    """企业微信 service.customer_acquisition 资源."""

    def get_bill_list(self, **fields: Unpack[GetBillListBody]) -> GetBillListResponse:
        """接口英文名：get_bill_list.

        该接口用于获取代支付流水。

        查询跨度不能超过31天。

        https://developer.work.weixin.qq.com/document/path/99602

        Args:
            **fields: GetBillListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                begin_time: 必填。流水记录开始时间。
                end_time: 必填。流水记录结束时间。
                auth_corp_id: 必填。授权企业corpid，协议字段 auth_corpid。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，默认值100，最大不超过1000。

        Returns:
            GetBillListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/customer_acquisition/get_bill_list",
            json=self._checked_body(
                GetBillListBody,
                fields,
                max_days=31,
            ),
            credential="suite",
            result_processor=response_parser(GetBillListResponse),
        )
