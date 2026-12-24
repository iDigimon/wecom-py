"""审批申请与模板接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.oa.approval import (
    ApplyEventBody,
    ApplyEventResponse,
    CopyTemplateBody,
    CopyTemplateResponse,
    CreateTemplateBody,
    CreateTemplateResponse,
    GetApprovalDataBody,
    GetApprovalDataResponse,
    GetApprovalDetailBody,
    GetApprovalDetailResponse,
    GetApprovalInfoBody,
    GetApprovalInfoResponse,
    GetOpenApprovalDataBody,
    GetOpenApprovalDataResponse,
    GetTemplateDetailBody,
    GetTemplateDetailResponse,
    UpdateTemplateBody,
)
from .. import WorkAPI


class ApprovalAPI(WorkAPI):
    """管理审批申请与模板."""

    def apply_event(self, **fields: Unpack[ApplyEventBody]) -> ApplyEventResponse:
        """接口英文名：applyevent.

        该接口用于提交审批申请。

        未启用模板审批人时，须指定 process。

        https://developer.work.weixin.qq.com/document/path/91853

        Args:
            **fields: ApplyEventBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                creator_user_id: 必填。申请人userid，此审批申请将以此员工身份提交，申请人需在应用可见范围内，
                    协议字段 creator_userid。
                template_id: 必填。模板id。可在“获取审批申请详情”、“审批状态变化回调通知”中获得，也可在审批模板的模板编辑页面链接中获得。
                    暂不支持通过接口提交[打卡补卡][调班]模板审批单。
                use_template_approver: 必填。审批人模式：0-通过接口指定审批人、
                    抄送人（此时process参数必填）; 1-使用此模板在管理后台设置的审批流程(需要保证审批流程中没有“申请人自选”节点)，
                    支持条件审批。默认为0。
                apply_data: 必填。表单控件的标识、类型与填写值，须匹配审批模板并提供所有必填控件的值。须含 contents。
                summary_list: 必填。显示在审批消息中的摘要，最多 3 行。每项须含 summary_info。
                choose_department: 提单者提单部门id，不填默认为主部门。
                process: 自定义审批流程，use_template_approver 为 0 或省略时必填。
                    可传 process_type、node_list。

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

    def copy_template(self, **fields: Unpack[CopyTemplateBody]) -> CopyTemplateResponse:
        """接口英文名：copytemplate.

        该接口用于复制/更新模板到企业。

        自建应用、代开发应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/92630

        Args:
            **fields: CopyTemplateBody 定义的关键字参数。
                open_template_id: 必填。服务商审批模板的唯一标识id。
                    可在“获取审批单据详情”、“审批状态变化回调通知”中获得，也可在服务商后台-应用管理-审批模板的模板编辑页面中获得。

        Returns:
            CopyTemplateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/approval/copytemplate",
            json=self._checked_body(CopyTemplateBody, fields),
            unsupported=("self-built", "customized"),
            result_processor=response_parser(CopyTemplateResponse),
        )

    def create_template(
        self, **fields: Unpack[CreateTemplateBody]
    ) -> CreateTemplateResponse:
        """接口英文名：create_template.

        该接口用于创建审批模板。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/97437

        Args:
            **fields: CreateTemplateBody 定义的关键字参数。
                template_name: 必填。模版名称数组。每项须含 text、lang。
                template_content: 必填。审批模版控件设置，由多个表单控件及其内容组成，其中包含需要对控件赋值的信息。须含 controls。

        Returns:
            CreateTemplateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/approval/create_template",
            json=self._checked_body(CreateTemplateBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(CreateTemplateResponse),
        )

    def get_approval_data(
        self, **fields: Unpack[GetApprovalDataBody]
    ) -> GetApprovalDataResponse:
        """接口英文名：getapprovaldata.

        该接口用于获取审批数据（旧）。

        结束时间须晚于开始时间，查询跨度不能超过30天。

        https://developer.work.weixin.qq.com/document/path/91530

        Args:
            **fields: GetApprovalDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。获取审批记录的开始时间。Unix时间戳，协议字段 starttime。
                end_time: 必填。获取审批记录的结束时间。Unix时间戳，协议字段 endtime。
                next_sp_num: 第一个拉取的审批单号，不填从该时间段的第一个审批单拉取，协议字段 next_spnum。

        Returns:
            GetApprovalDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/getapprovaldata",
            json=self._checked_body(
                GetApprovalDataBody,
                fields,
                max_days=30,
                strict_time=True,
            ),
            result_processor=response_parser(GetApprovalDataResponse),
        )

    def get_approval_detail(
        self, **fields: Unpack[GetApprovalDetailBody]
    ) -> GetApprovalDetailResponse:
        """接口英文名：getapprovaldetail.

        该接口用于获取审批申请详情。

        https://developer.work.weixin.qq.com/document/path/91983

        Args:
            **fields: GetApprovalDetailBody 定义的关键字参数。
                sp_no: 必填。审批单编号。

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

        结束时间须晚于开始时间，查询跨度不能超过31天。

        https://developer.work.weixin.qq.com/document/path/91816

        Args:
            **fields: GetApprovalInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。审批单提交的时间范围，开始时间，UNix时间戳，协议字段 starttime。
                end_time: 必填。审批单提交的时间范围，结束时间，Unix时间戳，协议字段 endtime。
                new_cursor: 必填。分页查询游标，默认为空串，后续使用返回的new_next_cursor进行分页拉取。
                size: 必填。每页请求的审批记录数。
                filters: 筛选条件，可对批量拉取的审批申请设置约束条件，支持设置多个条件。每项须含 key、value。

        Returns:
            GetApprovalInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/getapprovalinfo",
            json=self._checked_body(
                GetApprovalInfoBody,
                fields,
                max_days=31,
                strict_time=True,
            ),
            result_processor=response_parser(GetApprovalInfoResponse),
        )

    def get_open_approval_data(
        self, **fields: Unpack[GetOpenApprovalDataBody]
    ) -> GetOpenApprovalDataResponse:
        """接口英文名：getopenapprovaldata.

        该接口用于查询应用审批单的当前状态。

        https://developer.work.weixin.qq.com/document/path/90269

        Args:
            **fields: GetOpenApprovalDataBody 定义的关键字参数。
                third_no: 必填。审批单号，由开发者自行定义，不可重复，协议字段 thirdNo。

        Returns:
            GetOpenApprovalDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/getopenapprovaldata",
            json=self._checked_body(GetOpenApprovalDataBody, fields),
            result_processor=response_parser(GetOpenApprovalDataResponse),
        )

    def get_template_detail(
        self, **fields: Unpack[GetTemplateDetailBody]
    ) -> GetTemplateDetailResponse:
        """接口英文名：gettemplatedetail.

        该接口用于获取审批模板详情。

        https://developer.work.weixin.qq.com/document/path/91982

        Args:
            **fields: GetTemplateDetailBody 定义的关键字参数。
                template_id: 必填。模板的唯一标识id。
                    可在“获取审批单据详情”、“审批状态变化回调通知”中获得，也可在审批模板的模板编辑页面浏览器Url链接中获得。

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

    def update_template(self, **fields: Unpack[UpdateTemplateBody]) -> StatusResponse:
        """接口英文名：update_template.

        该接口用于更新审批模板。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/97438

        Args:
            **fields: UpdateTemplateBody 定义的关键字参数。
                template_id: 必填。模版id。
                template_name: 必填。模版名称数组。每项须含 text、lang。
                template_content: 必填。审批模版控件设置，可以参考一节 template_content 参数说明。须含 controls。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/approval/update_template",
            json=self._checked_body(UpdateTemplateBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )
