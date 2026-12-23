"""企业微信 kf.servicer 接口."""

from typing_extensions import Unpack

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.kf.servicer import (
    AddBody,
    AddResponse,
    DelBody,
    DelResponse,
    ListResponse,
)
from ...models.query import OpenKfIdParams
from .. import WorkAPI


class ServicerAPI(WorkAPI):
    """企业微信 kf.servicer 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加接待人员。

        https://developer.work.weixin.qq.com/document/path/94646

        Args:
            **fields: AddBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/servicer/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    def del_(self, **fields: Unpack[DelBody]) -> DelResponse:
        """接口英文名：del.

        该接口用于删除接待人员。

        https://developer.work.weixin.qq.com/document/path/94647

        Args:
            **fields: DelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_kf_id。

        Returns:
            DelResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/servicer/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(DelResponse),
        )

    @renamed_keywords(open_kfid="open_kf_id")
    def list(self, *, open_kf_id: str) -> ListResponse:
        """接口英文名：list.

        该接口用于获取接待人员列表。

        https://developer.work.weixin.qq.com/document/path/94645

        Args:
            open_kf_id: 要查询接待人员的微信客服账号 ID。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/kf/servicer/list",
            params=OpenKfIdParams(open_kf_id=open_kf_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )
