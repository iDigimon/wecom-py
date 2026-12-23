"""企业微信 oa.approval 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.oa.approval import (
    CopyTemplateBody,
    CopyTemplateResponse,
    CreateTemplateBody,
    CreateTemplateResponse,
    UpdateTemplateBody,
)
from .. import WorkAPI


class ApprovalAPI(WorkAPI):
    """企业微信 oa.approval 资源."""

    def copy_template(self, **fields: Unpack[CopyTemplateBody]) -> CopyTemplateResponse:
        """接口英文名：copytemplate.

        该接口用于复制/更新模板到企业。

        自建应用、代开发应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/92630

        Args:
            **fields: CopyTemplateBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: CreateTemplateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 template_name、template_content。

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

    def update_template(self, **fields: Unpack[UpdateTemplateBody]) -> StatusResponse:
        """接口英文名：update_template.

        该接口用于更新审批模板。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/97438

        Args:
            **fields: UpdateTemplateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 template_id、template_name、template_content。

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
