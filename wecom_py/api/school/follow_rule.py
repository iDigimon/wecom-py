"""家长添加老师的规则接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.school.follow_rule import (
    AddFollowRuleBody,
    AddFollowRuleResponse,
    DelFollowRuleBody,
    EditFollowRuleBody,
    ListFollowRuleResponse,
)
from .. import WorkAPI


class FollowRuleAPI(WorkAPI):
    """管理家长添加老师的规则."""

    def add_follow_rule(
        self, **fields: Unpack[AddFollowRuleBody]
    ) -> AddFollowRuleResponse:
        """接口英文名：add_follow_rule.

        该接口用于添加规则配置。

        https://developer.work.weixin.qq.com/document/path/92289

        Args:
            **fields: AddFollowRuleBody 定义的关键字参数。
                external_subscriber_range: 必填。适用规则的家长范围对象，按协议原名填写。
                user_range: 必填。允许家长添加好友的教师范围对象，按协议原名填写。

        Returns:
            AddFollowRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_follow_rule",
            json=self._checked_body(AddFollowRuleBody, fields),
            result_processor=response_parser(AddFollowRuleResponse),
        )

    def del_follow_rule(self, **fields: Unpack[DelFollowRuleBody]) -> StatusResponse:
        """接口英文名：del_follow_rule.

        该接口用于删除规则配置。

        https://developer.work.weixin.qq.com/document/path/92289

        Args:
            **fields: DelFollowRuleBody 定义的关键字参数。
                rule_id: 必填。规则id，从1开始自增。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_follow_rule",
            json=self._checked_body(DelFollowRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit_follow_rule(self, **fields: Unpack[EditFollowRuleBody]) -> StatusResponse:
        """接口英文名：edit_follow_rule.

        该接口用于编辑规则配置。

        https://developer.work.weixin.qq.com/document/path/92289

        Args:
            **fields: EditFollowRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                rule_id: 必填。规则id，从1开始自增。
                external_subscriber_range: 适用规则的家长范围对象，按协议原名填写。
                user_range: 允许家长添加好友的教师范围对象，按协议原名填写。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/edit_follow_rule",
            json=self._checked_body(EditFollowRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def list_follow_rule(self) -> ListFollowRuleResponse:
        """接口英文名：list_follow_rule.

        该接口用于获取家长可添加老师的规则配置。

        https://developer.work.weixin.qq.com/document/path/92289

        Returns:
            ListFollowRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/list_follow_rule",
            allow_retry=True,
            result_processor=response_parser(ListFollowRuleResponse),
        )
