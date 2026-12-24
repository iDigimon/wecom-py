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
            **fields: GetApplyIdListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                business_type: 必填。高级账号类型，1 邮件，2 文档，3 微盘，4 会议。
                user_id: 必填。提出申请的成员 ID，协议字段 userid。
                limit: 分页查询的数据上限。
                    默认100，最大200注意：不保证每次返回的数据刚好为指定limit，须用返回的has_more判断是否继续请求。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                req_type: 0-所有 1-仅api单 2-非api 申请单， 默认为0。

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
            **fields: GetApprovalInfoBody 定义的关键字参数。
                apply_id: 必填。申请id。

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
            **fields: SetApprovalDetailBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                approval_id: 必填。审批id，注意：应用生成审批id后，审批id和申请id是一一对应的，不可改变。
                approval_status: 必填。审批单状态：1-审批中; 2-已驳回; 3-已同意; 101-已撤销。
                apply_id: 必填。申请id。
                approval_url: 必填。审批详情页地址。
                process_list: 审批流程节点列表。可传 node_list。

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
