"""企业微信 security.member_oper_log 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.security.member_oper_log import (
    ListBody,
    ListResponse,
)
from .. import WorkAPI


class MemberOperLogAPI(WorkAPI):
    """企业微信 security.member_oper_log 资源."""

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取成员操作记录。

        结束时间须晚于开始时间，查询跨度不能超过7天。

        https://developer.work.weixin.qq.com/document/path/100178

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。开始时间取值范围：不早于180天前。
                end_time: 必填。结束时间取值范围：大于start_time，小于当前时间。开始时间和结束时间之间的跨度不能超过7天。
                oper_type: 要查询的操作类型。
                user_id: 成员标识，协议字段 userid。
                cursor: 分页游标。不填表示首页。
                limit: 最大记录数。
                    不填默认最多获取400个记录取值范围：1 ~ 400`注意：不保证每次返回的数据刚好为指定limit`，
                    必须用返回的 `has_more` 判断是否继续请求。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/member_oper_log/list",
            json=self._checked_body(
                ListBody,
                fields,
                max_days=7,
                strict_time=True,
            ),
            result_processor=response_parser(ListResponse),
        )
