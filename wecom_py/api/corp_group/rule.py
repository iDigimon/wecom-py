"""企业微信 corp_group.rule 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.corp_group.rule import (
    AddRuleBody,
    AddRuleResponse,
    DeleteRuleBody,
    GetRuleInfoBody,
    GetRuleInfoResponse,
    ListIdsBody,
    ListIdsResponse,
    ModifyRuleBody,
)
from .. import WorkAPI


class RuleAPI(WorkAPI):
    """企业微信 corp_group.rule 资源."""

    def add_rule(self, **fields: Unpack[AddRuleBody]) -> AddRuleResponse:
        """接口英文名：add_rule.

        该接口用于新增对接规则。

        https://developer.work.weixin.qq.com/document/path/95634

        Args:
            **fields: AddRuleBody 定义的关键字参数。
                chain_id: 必填。上下游id。
                rule_info: 必填。上下游关系规则的详情。可传 owner_corp_range、member_corp_range。

        Returns:
            AddRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/rule/add_rule",
            json=self._checked_body(AddRuleBody, fields),
            result_processor=response_parser(AddRuleResponse),
        )

    def delete_rule(self, **fields: Unpack[DeleteRuleBody]) -> StatusResponse:
        """接口英文名：delete_rule.

        该接口用于删除对接规则。

        https://developer.work.weixin.qq.com/document/path/95632

        Args:
            **fields: DeleteRuleBody 定义的关键字参数。
                chain_id: 必填。上下游id。
                rule_id: 必填。上下游规则id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/rule/delete_rule",
            json=self._checked_body(DeleteRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_rule_info(self, **fields: Unpack[GetRuleInfoBody]) -> GetRuleInfoResponse:
        """接口英文名：get_rule_info.

        该接口用于获取对接规则详情。

        https://developer.work.weixin.qq.com/document/path/95633

        Args:
            **fields: GetRuleInfoBody 定义的关键字参数。
                chain_id: 必填。上下游id。
                rule_id: 必填。上下游规则id。

        Returns:
            GetRuleInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/rule/get_rule_info",
            json=self._checked_body(GetRuleInfoBody, fields),
            result_processor=response_parser(GetRuleInfoResponse),
        )

    def list_ids(self, **fields: Unpack[ListIdsBody]) -> ListIdsResponse:
        """接口英文名：list_ids.

        该接口用于获取对接规则id列表。

        https://developer.work.weixin.qq.com/document/path/95631

        Args:
            **fields: ListIdsBody 定义的关键字参数。
                chain_id: 必填。上下游id。

        Returns:
            ListIdsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/rule/list_ids",
            json=self._checked_body(ListIdsBody, fields),
            result_processor=response_parser(ListIdsResponse),
        )

    def modify_rule(self, **fields: Unpack[ModifyRuleBody]) -> StatusResponse:
        """接口英文名：modify_rule.

        该接口用于更新对接规则。

        https://developer.work.weixin.qq.com/document/path/95635

        Args:
            **fields: ModifyRuleBody 定义的关键字参数。
                chain_id: 必填。上下游id。
                rule_id: 必填。上下游规则id。
                rule_info: 必填。上下游关系规则的详情。可传 owner_corp_range、member_corp_range。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corpgroup/rule/modify_rule",
            json=self._checked_body(ModifyRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )
