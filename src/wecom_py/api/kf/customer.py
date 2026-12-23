"""企业微信 kf.customer 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.kf.customer import (
    BatchGetBody,
    BatchGetResponse,
    CancelUpgradeServiceBody,
    GetUpgradeServiceConfigResponse,
    UpgradeServiceBody,
)
from .. import WorkAPI


class CustomerAPI(WorkAPI):
    """企业微信 kf.customer 资源."""

    def batch_get(self, **fields: Unpack[BatchGetBody]) -> BatchGetResponse:
        """接口英文名：batchget.

        该接口用于获取客户基础信息。

        https://developer.work.weixin.qq.com/document/path/95159

        Args:
            **fields: BatchGetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 external_user_id_list。

        Returns:
            BatchGetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/customer/batchget",
            json=self._checked_body(BatchGetBody, fields),
            result_processor=response_parser(BatchGetResponse),
        )

    def cancel_upgrade_service(
        self, **fields: Unpack[CancelUpgradeServiceBody]
    ) -> StatusResponse:
        """接口英文名：cancel_upgrade_service.

        该接口用于为客户取消推荐。

        https://developer.work.weixin.qq.com/document/path/94674

        Args:
            **fields: CancelUpgradeServiceBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id、external_user_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/customer/cancel_upgrade_service",
            json=self._checked_body(CancelUpgradeServiceBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_upgrade_service_config(self) -> GetUpgradeServiceConfigResponse:
        """接口英文名：get_upgrade_service_config.

        该接口用于获取配置的专员与客户群。

        https://developer.work.weixin.qq.com/document/path/94674

        Returns:
            GetUpgradeServiceConfigResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/kf/customer/get_upgrade_service_config",
            result_processor=response_parser(GetUpgradeServiceConfigResponse),
        )

    def upgrade_service(self, **fields: Unpack[UpgradeServiceBody]) -> StatusResponse:
        """接口英文名：upgrade_service.

        该接口用于为客户升级为专员或客户群服务。

        https://developer.work.weixin.qq.com/document/path/94674

        Args:
            **fields: UpgradeServiceBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id、external_user_id、type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/customer/upgrade_service",
            json=self._checked_body(UpgradeServiceBody, fields),
            result_processor=response_parser(StatusResponse),
        )
