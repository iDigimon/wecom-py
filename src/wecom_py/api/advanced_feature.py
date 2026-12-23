"""企业微信 advanced_feature 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.advanced_feature import (
    GetApplyIdListBody,
    GetApplyIdListResponse,
    GetApprovalInfoBody,
    GetApprovalInfoResponse,
    SetApprovalDetailBody,
)
from . import WorkAPI


class AdvancedFeatureAPI(WorkAPI):
    """企业微信 advanced_feature 资源."""

    def get_apply_id_list(
        self, **fields: Unpack[GetApplyIdListBody]
    ) -> GetApplyIdListResponse:
        """接口英文名：get_apply_id_list.

        该接口用于批量获取申请单ID。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99883

        Args:
            **fields: GetApplyIdListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 business_type。

        Returns:
            GetApplyIdListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_feature/get_apply_id_list",
            json=self._checked_body(GetApplyIdListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetApplyIdListResponse),
        )

    def get_approval_info(
        self, **fields: Unpack[GetApprovalInfoBody]
    ) -> GetApprovalInfoResponse:
        """接口英文名：get_approval_info.

        该接口用于获取申请单详细信息。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99885

        Args:
            **fields: GetApprovalInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 apply_id。

        Returns:
            GetApprovalInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_feature/get_approval_info",
            json=self._checked_body(GetApprovalInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetApprovalInfoResponse),
        )

    def set_approval_detail(
        self, **fields: Unpack[SetApprovalDetailBody]
    ) -> StatusResponse:
        """接口英文名：set_approval_detail.

        该接口用于设置审批单审批信息。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99880

        Args:
            **fields: SetApprovalDetailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 approval_id、approval_status、apply_id、approval_url。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_feature/set_approval_detail",
            json=self._checked_body(SetApprovalDetailBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
