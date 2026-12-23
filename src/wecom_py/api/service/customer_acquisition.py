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

        https://developer.work.weixin.qq.com/document/path/99602

        Args:
            **fields: GetBillListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 begin_time、end_time、auth_corp_id。

        Returns:
            GetBillListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/customer_acquisition/get_bill_list",
            json=self._checked_body(GetBillListBody, fields),
            credential="suite",
            result_processor=response_parser(GetBillListResponse),
        )
