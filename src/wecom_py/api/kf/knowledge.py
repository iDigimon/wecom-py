"""企业微信 kf.knowledge 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.kf.knowledge import (
    AddGroupBody,
    AddIntentBody,
    AddIntentResponse,
    DelGroupBody,
    DelIntentBody,
    ListGroupBody,
    ListGroupResponse,
    ListIntentBody,
    ListIntentResponse,
    ModGroupBody,
    ModIntentBody,
)
from .. import WorkAPI


class KnowledgeAPI(WorkAPI):
    """企业微信 kf.knowledge 资源."""

    def add_group(self, **fields: Unpack[AddGroupBody]) -> StatusResponse:
        """接口英文名：add_group.

        该接口用于添加分组。

        https://developer.work.weixin.qq.com/document/path/95971

        Args:
            **fields: AddGroupBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 name。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/add_group",
            json=self._checked_body(AddGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def add_intent(self, **fields: Unpack[AddIntentBody]) -> AddIntentResponse:
        """接口英文名：add_intent.

        该接口用于添加问答。

        https://developer.work.weixin.qq.com/document/path/95972

        Args:
            **fields: AddIntentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id、question、answers。

        Returns:
            AddIntentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/add_intent",
            json=self._checked_body(AddIntentBody, fields),
            result_processor=response_parser(AddIntentResponse),
        )

    def del_group(self, **fields: Unpack[DelGroupBody]) -> StatusResponse:
        """接口英文名：del_group.

        该接口用于删除分组。

        https://developer.work.weixin.qq.com/document/path/95971

        Args:
            **fields: DelGroupBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/del_group",
            json=self._checked_body(DelGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def del_intent(self, **fields: Unpack[DelIntentBody]) -> StatusResponse:
        """接口英文名：del_intent.

        该接口用于删除问答。

        https://developer.work.weixin.qq.com/document/path/95972

        Args:
            **fields: DelIntentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 intent_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/del_intent",
            json=self._checked_body(DelIntentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def list_group(self, **fields: Unpack[ListGroupBody]) -> ListGroupResponse:
        """接口英文名：list_group.

        该接口用于获取分组列表。

        https://developer.work.weixin.qq.com/document/path/95971

        Args:
            **fields: ListGroupBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/list_group",
            json=wire_body(ListGroupBody, fields),
            result_processor=response_parser(ListGroupResponse),
        )

    def list_intent(self, **fields: Unpack[ListIntentBody]) -> ListIntentResponse:
        """接口英文名：list_intent.

        该接口用于获取问答列表。

        https://developer.work.weixin.qq.com/document/path/95972

        Args:
            **fields: ListIntentBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListIntentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/list_intent",
            json=wire_body(ListIntentBody, fields),
            result_processor=response_parser(ListIntentResponse),
        )

    def mod_group(self, **fields: Unpack[ModGroupBody]) -> StatusResponse:
        """接口英文名：mod_group.

        该接口用于修改分组。

        https://developer.work.weixin.qq.com/document/path/95971

        Args:
            **fields: ModGroupBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id、name。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/mod_group",
            json=self._checked_body(ModGroupBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def mod_intent(self, **fields: Unpack[ModIntentBody]) -> StatusResponse:
        """接口英文名：mod_intent.

        该接口用于修改问答。

        https://developer.work.weixin.qq.com/document/path/95972

        Args:
            **fields: ModIntentBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 intent_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/mod_intent",
            json=self._checked_body(ModIntentBody, fields),
            result_processor=response_parser(StatusResponse),
        )
