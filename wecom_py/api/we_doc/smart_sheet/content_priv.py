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
            **fields: CreateRuleBody 定义的关键字参数。
                doc_id: 必填。智能表ID，通过创建后获得，协议字段 docid。
                name: 必填。更新权限名称，仅当type为2时有效。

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
            **fields: DeleteRuleBody 定义的关键字参数。
                doc_id: 必填。智能表ID，通过创建后获得，协议字段 docid。
                rule_id_list: 必填。需要查询的规则id列表，查询额外权限时填写。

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
            **fields: GetSheetPrivBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能表ID，通过创建后获得，协议字段 docid。
                type: 必填。权限规则类型，1-全员权限，2-额外权限。
                rule_id_list: 需要查询的规则id列表，查询额外权限时填写。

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
            **fields: ModRuleMemberBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能表ID，通过创建后获得，协议字段 docid。
                rule_id: 必填。当type为2时必填。
                add_member_range: 新增成员。可传 userid_list。
                del_member_range: 删除成员。可传 userid_list。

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

        type 为 2 时须提供 rule_id。

        https://developer.work.weixin.qq.com/document/path/99935

        Args:
            **fields: UpdateSheetPrivBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能表ID，通过创建后获得，协议字段 docid。
                type: 必填。权限规则类型，1-全员权限，2-额外权限。
                rule_id: 当type为2时必填。
                name: 更新权限名称，仅当type为2时有效。
                priv_list: 针对不同子表设置内容权限。每项可传 sheet_id、priv、can_insert_record 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/content_priv/update_sheet_priv",
            json=self._checked_body(
                UpdateSheetPrivBody,
                fields,
                required=("rule_id",) if fields.get("type") == 2 else (),
            ),
            result_processor=response_parser(StatusResponse),
        )
