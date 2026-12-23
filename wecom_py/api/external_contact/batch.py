"""企业微信 external_contact.batch 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.external_contact.batch import (
    GetByUserBody,
    GetByUserResponse,
)
from .. import WorkAPI


class BatchAPI(WorkAPI):
    """企业微信 external_contact.batch 资源."""

    def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user.

        该接口用于批量获取客户详情。

        https://developer.work.weixin.qq.com/document/path/92994

        Args:
            **fields: GetByUserBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id_list: 必填。企业成员的userid列表，字符串类型，最多支持100个，协议字段 userid_list。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取最大值。

        Returns:
            GetByUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/batch/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )
