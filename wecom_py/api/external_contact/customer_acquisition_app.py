"""企业微信 external_contact.customer_acquisition_app 接口."""

from ...core.responses import response_parser
from ...models.external_contact.customer_acquisition_app import (
    GetPermitResponse,
)
from .. import WorkAPI


class CustomerAcquisitionAppAPI(WorkAPI):
    """企业微信 external_contact.customer_acquisition_app 资源."""

    def get_permit(self) -> GetPermitResponse:
        """接口英文名：get_permit.

        该接口用于获取客户可建联成员。

        自建应用、代开发应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/101146

        Returns:
            GetPermitResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/customer_acquisition_app/get_permit",
            unsupported=("self-built", "customized"),
            result_processor=response_parser(GetPermitResponse),
        )
