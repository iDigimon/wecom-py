"""企业微信 contact_rule 接口."""

from typing_extensions import Unpack

from ..core.models import JSONValue, StatusResponse, validate_json_object
from ..core.responses import response_parser
from ..models.contact_rule import (
    CreateBody,
    CreateResponse,
    DeleteBody,
    ListResponse,
    UpdateBody,
    UpdateResponse,
)
from . import WorkAPI


class ContactRuleAPI(WorkAPI):
    """企业微信 contact_rule 资源."""

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建规则。

        https://developer.work.weixin.qq.com/document/path/101536

        Args:
            **fields: CreateBody 定义的关键字参数。
                rules: 必填。要创建的规则列表，最多支持 100 条。每项可传 rule_type、rule_id、range 等。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/contactrule/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除规则。

        https://developer.work.weixin.qq.com/document/path/101540

        Args:
            **fields: DeleteBody 定义的关键字参数。
                rule_ids: 必填。要删除的规则 ID 列表，最多支持 100 个。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/contactrule/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def list(self, **fields: JSONValue) -> ListResponse:
        """接口英文名：list.

        该接口用于读取规则列表。

        https://developer.work.weixin.qq.com/document/path/101537

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/contactrule/list",
            json=validate_json_object(fields),
            result_processor=response_parser(ListResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于修改规则。

        https://developer.work.weixin.qq.com/document/path/101539

        Args:
            **fields: UpdateBody 定义的关键字参数。
                rules: 必填。要修改的规则列表，最多支持 100 条。每项可传 rule_type、rule_id、range 等。

        Returns:
            UpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/contactrule/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )
