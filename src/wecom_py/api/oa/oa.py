"""企业微信 oa.oa 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.oa.oa import (
    ApplyEventBody,
    ApplyEventResponse,
    GetApprovalDetailBody,
    GetApprovalDetailResponse,
    GetApprovalInfoBody,
    GetApprovalInfoResponse,
    GetTemplateDetailBody,
    GetTemplateDetailResponse,
)
from .. import WorkAPI


class OaAPI(WorkAPI):
    """企业微信 oa.oa 资源."""

    def apply_event(self, **fields: Unpack[ApplyEventBody]) -> ApplyEventResponse:
        """接口英文名：applyevent.

        该接口用于提交审批申请。

        未启用模板审批人时，须指定 process。

        https://developer.work.weixin.qq.com/document/path/91853

        Args:
            **fields: ApplyEventBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 creator_user_id、template_id、apply_data、summary_list。

        Returns:
            ApplyEventResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/applyevent",
            json=self._checked_body(
                ApplyEventBody,
                fields,
                required=("process",)
                if fields.get("use_template_approver", 0) == 0
                else (),
            ),
            result_processor=response_parser(ApplyEventResponse),
        )

    def get_approval_detail(
        self, **fields: Unpack[GetApprovalDetailBody]
    ) -> GetApprovalDetailResponse:
        """接口英文名：getapprovaldetail.

        该接口用于获取审批申请详情。

        https://developer.work.weixin.qq.com/document/path/91983

        Args:
            **fields: GetApprovalDetailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 sp_no。

        Returns:
            GetApprovalDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/getapprovaldetail",
            json=self._checked_body(GetApprovalDetailBody, fields),
            result_processor=response_parser(GetApprovalDetailResponse),
        )

    def get_approval_info(
        self, **fields: Unpack[GetApprovalInfoBody]
    ) -> GetApprovalInfoResponse:
        """接口英文名：getapprovalinfo.

        该接口用于批量获取审批单号。

        https://developer.work.weixin.qq.com/document/path/91816

        Args:
            **fields: GetApprovalInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            GetApprovalInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/getapprovalinfo",
            json=self._checked_body(GetApprovalInfoBody, fields),
            result_processor=response_parser(GetApprovalInfoResponse),
        )

    def get_template_detail(
        self, **fields: Unpack[GetTemplateDetailBody]
    ) -> GetTemplateDetailResponse:
        """接口英文名：gettemplatedetail.

        该接口用于获取审批模板详情。

        https://developer.work.weixin.qq.com/document/path/91982

        Args:
            **fields: GetTemplateDetailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 template_id。

        Returns:
            GetTemplateDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/gettemplatedetail",
            json=self._checked_body(GetTemplateDetailBody, fields),
            result_processor=response_parser(GetTemplateDetailResponse),
        )
