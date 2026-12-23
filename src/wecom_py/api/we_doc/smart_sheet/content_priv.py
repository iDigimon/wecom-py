"""企业微信 we_doc.smart_sheet.content_priv 接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ....models.we_doc.smart_sheet.content_priv import (
    CreateRuleBody,
    CreateRuleResponse,
    DeleteRuleBody,
    GetSheetPrivBody,
    GetSheetPrivResponse,
    ModRuleMemberBody,
    UpdateSheetPrivBody,
)
from ... import WorkAPI


class ContentPrivAPI(WorkAPI):
    """企业微信 we_doc.smart_sheet.content_priv 资源."""

    def create_rule(self, **fields: Unpack[CreateRuleBody]) -> CreateRuleResponse:
        """接口英文名：create_rule.

        该接口用于新增智能表格指定成员额外权限。

        https://developer.work.weixin.qq.com/document/path/99935

        Args:
            **fields: CreateRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、name。

        Returns:
            CreateRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/create_rule",
            json=self._checked_body(CreateRuleBody, fields),
            result_processor=response_parser(CreateRuleResponse),
        )

    def delete_rule(self, **fields: Unpack[DeleteRuleBody]) -> StatusResponse:
        """接口英文名：delete_rule.

        该接口用于删除智能表格指定成员额外权限。

        https://developer.work.weixin.qq.com/document/path/99935

        Args:
            **fields: DeleteRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、rule_id_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/delete_rule",
            json=self._checked_body(DeleteRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_sheet_priv(
        self, **fields: Unpack[GetSheetPrivBody]
    ) -> GetSheetPrivResponse:
        """接口英文名：get_sheet_priv.

        该接口用于查询智能表格子表权限。

        https://developer.work.weixin.qq.com/document/path/99935

        Args:
            **fields: GetSheetPrivBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、type。

        Returns:
            GetSheetPrivResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/get_sheet_priv",
            json=self._checked_body(GetSheetPrivBody, fields),
            result_processor=response_parser(GetSheetPrivResponse),
        )

    def mod_rule_member(self, **fields: Unpack[ModRuleMemberBody]) -> StatusResponse:
        """接口英文名：mod_rule_member.

        该接口用于更新智能表格指定成员额外权限。

        https://developer.work.weixin.qq.com/document/path/99935

        Args:
            **fields: ModRuleMemberBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、rule_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/mod_rule_member",
            json=self._checked_body(ModRuleMemberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_sheet_priv(
        self, **fields: Unpack[UpdateSheetPrivBody]
    ) -> StatusResponse:
        """接口英文名：update_sheet_priv.

        该接口用于更新智能表格子表权限。

        https://developer.work.weixin.qq.com/document/path/99935

        Args:
            **fields: UpdateSheetPrivBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/update_sheet_priv",
            json=self._checked_body(UpdateSheetPrivBody, fields),
            result_processor=response_parser(StatusResponse),
        )
