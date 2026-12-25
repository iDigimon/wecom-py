"""客户联系敏感词规则接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.external_contact.intercept_rule import (
    AddInterceptRuleBody,
    AddInterceptRuleResponse,
    DelInterceptRuleBody,
    GetInterceptRuleBody,
    GetInterceptRuleListResponse,
    GetInterceptRuleResponse,
    UpdateInterceptRuleBody,
    _check_intercept_range,
)
from .. import WorkAPI


class InterceptRuleAPI(WorkAPI):
    """管理客户联系敏感词规则."""

    def add_intercept_rule(
        self, **fields: Unpack[AddInterceptRuleBody]
    ) -> AddInterceptRuleResponse:
        """接口英文名：add_intercept_rule.

        该接口用于新建敏感词规则。

        applicable_range 须包含成员或部门。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: AddInterceptRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                rule_name: 必填。规则名称，长度1~20个utf8字符。
                word_list: 必填。敏感词列表，敏感词长度1~32个utf8字符，列表大小不能超过300个。
                intercept_type: 必填。拦截方式，1:警告并拦截发送；2:仅发警告。
                applicable_range: 必填。需要执行拦截规则的成员和部门。可传 user_list、department_list。
                semantics_list: 额外的拦截语义规则，1：手机号、2：邮箱地址、3：红包。

        Returns:
            AddInterceptRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_intercept_rule",
            json=self._checked_body(
                AddInterceptRuleBody,
                fields,
                check=_check_intercept_range,
            ),
            result_processor=response_parser(AddInterceptRuleResponse),
        )

    def del_intercept_rule(
        self, **fields: Unpack[DelInterceptRuleBody]
    ) -> StatusResponse:
        """接口英文名：del_intercept_rule.

        该接口用于删除敏感词规则。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: DelInterceptRuleBody 定义的关键字参数。
                rule_id: 必填。规则id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_intercept_rule",
            json=self._checked_body(DelInterceptRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_intercept_rule(
        self, **fields: Unpack[GetInterceptRuleBody]
    ) -> GetInterceptRuleResponse:
        """接口英文名：get_intercept_rule.

        该接口用于获取敏感词规则详情。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: GetInterceptRuleBody 定义的关键字参数。
                rule_id: 必填。规则id。

        Returns:
            GetInterceptRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_intercept_rule",
            json=self._checked_body(GetInterceptRuleBody, fields),
            result_processor=response_parser(GetInterceptRuleResponse),
        )

    def get_intercept_rule_list(self) -> GetInterceptRuleListResponse:
        """接口英文名：get_intercept_rule_list.

        该接口用于获取敏感词规则列表。

        https://developer.work.weixin.qq.com/document/path/95097

        Returns:
            GetInterceptRuleListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_intercept_rule_list",
            allow_retry=True,
            result_processor=response_parser(GetInterceptRuleListResponse),
        )

    def update_intercept_rule(
        self, **fields: Unpack[UpdateInterceptRuleBody]
    ) -> StatusResponse:
        """接口英文名：update_intercept_rule.

        该接口用于修改敏感词规则。

        https://developer.work.weixin.qq.com/document/path/95097

        Args:
            **fields: UpdateInterceptRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                rule_id: 必填。规则id。
                rule_name: 规则名称，长度1~20个utf8字符。
                word_list: 敏感词列表，敏感词长度1~32个utf8字符，列表大小不能超过300个。
                extra_rule: 额外的规则。可传 semantics_list。
                intercept_type: 拦截方式，1:警告并拦截发送；2:仅发警告。
                add_applicable_range: 需要新增的使用范围。可传 user_list、department_list。
                remove_applicable_range: 需要删除的使用范围。可传 user_list、department_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/update_intercept_rule",
            json=self._checked_body(UpdateInterceptRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )
