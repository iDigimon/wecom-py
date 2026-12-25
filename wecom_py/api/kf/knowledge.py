"""企业微信 kf.knowledge 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.kf.knowledge import (
    AddGroupBody,
    AddGroupResponse,
    AddIntentBody,
    AddIntentResponse,
    DelGroupBody,
    DelIntentBody,
    ListGroupBody,
    ListGroupResponse,
    ListIntentBody,
    ListIntentResponse,
    ModGroupBody,
    ModGroupResponse,
    ModIntentBody,
    ModIntentResponse,
)
from .. import WorkAPI


class KnowledgeAPI(WorkAPI):
    """企业微信 kf.knowledge 资源."""

    def add_group(self, **fields: Unpack[AddGroupBody]) -> AddGroupResponse:
        """接口英文名：add_group.

        该接口用于添加分组。

        https://developer.work.weixin.qq.com/document/path/95971

        Args:
            **fields: AddGroupBody 定义的关键字参数。
                name: 必填。分组名。不超过12个字。

        Returns:
            AddGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/add_group",
            identities=("self-built",),
            json=self._checked_body(AddGroupBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(AddGroupResponse),
        )

    def add_intent(self, **fields: Unpack[AddIntentBody]) -> AddIntentResponse:
        """接口英文名：add_intent.

        该接口用于添加问答。

        https://developer.work.weixin.qq.com/document/path/95972

        Args:
            **fields: AddIntentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                group_id: 必填。分组ID。
                question: 必填。主问题。须含 text。
                answers: 必填。回答列表。目前仅支持1个。每项可传 text、attachments。
                similar_questions: 相似问题。可传 items。

        Returns:
            AddIntentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/add_intent",
            identities=("self-built",),
            json=self._checked_body(AddIntentBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(AddIntentResponse),
        )

    def del_group(self, **fields: Unpack[DelGroupBody]) -> StatusResponse:
        """接口英文名：del_group.

        该接口用于删除分组。

        https://developer.work.weixin.qq.com/document/path/95971

        Args:
            **fields: DelGroupBody 定义的关键字参数。
                group_id: 必填。分组ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/del_group",
            identities=("self-built",),
            json=self._checked_body(DelGroupBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def del_intent(self, **fields: Unpack[DelIntentBody]) -> StatusResponse:
        """接口英文名：del_intent.

        该接口用于删除问答。

        https://developer.work.weixin.qq.com/document/path/95972

        Args:
            **fields: DelIntentBody 定义的关键字参数。
                intent_id: 必填。问答ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/del_intent",
            identities=("self-built",),
            json=self._checked_body(DelIntentBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def list_group(self, **fields: Unpack[ListGroupBody]) -> ListGroupResponse:
        """接口英文名：list_group.

        该接口用于获取分组列表。

        https://developer.work.weixin.qq.com/document/path/95971

        Args:
            **fields: ListGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 上一次调用时返回的`next_cursor`，第一次拉取可以不填。
                limit: 每次拉取的数据量，默认值500，最大值为1000。
                group_id: 分组ID。

        Returns:
            ListGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/list_group",
            identities=("self-built",),
            json=wire_body(ListGroupBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListGroupResponse),
        )

    def list_intent(self, **fields: Unpack[ListIntentBody]) -> ListIntentResponse:
        """接口英文名：list_intent.

        该接口用于获取问答列表。

        https://developer.work.weixin.qq.com/document/path/95972

        Args:
            **fields: ListIntentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 上一次调用时返回的`next_cursor`，第一次拉取可以不填。
                limit: 每次拉取的数据量，默认值500，最大值为1000。
                group_id: 分组ID。
                intent_id: 问答ID。

        Returns:
            ListIntentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/list_intent",
            identities=("self-built",),
            json=wire_body(ListIntentBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListIntentResponse),
        )

    def mod_group(self, **fields: Unpack[ModGroupBody]) -> ModGroupResponse:
        """接口英文名：mod_group.

        该接口用于修改分组。

        https://developer.work.weixin.qq.com/document/path/95971

        Args:
            **fields: ModGroupBody 定义的关键字参数。
                group_id: 必填。分组ID。
                name: 必填。分组名。不超过12个字。

        Returns:
            ModGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/mod_group",
            identities=("self-built",),
            json=self._checked_body(ModGroupBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ModGroupResponse),
        )

    def mod_intent(self, **fields: Unpack[ModIntentBody]) -> ModIntentResponse:
        """接口英文名：mod_intent.

        该接口用于修改问答。

        https://developer.work.weixin.qq.com/document/path/95972

        Args:
            **fields: ModIntentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                intent_id: 必填。问答ID。
                question: 主问题。须含 text。
                similar_questions: 相似问题。可传 items。
                answers: 回答列表。目前仅支持1个。每项可传 text、attachments。

        Returns:
            ModIntentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/knowledge/mod_intent",
            identities=("self-built",),
            json=self._checked_body(ModIntentBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ModIntentResponse),
        )
