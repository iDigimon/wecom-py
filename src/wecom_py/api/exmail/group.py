"""企业微信 exmail.group 接口."""

from typing import Optional

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.exmail.group import (
    CreateBody,
    DeleteBody,
    GetResponse,
    SearchResponse,
    UpdateBody,
)
from ...models.query import GroupIdParams, MailGroupSearchParams
from .. import WorkAPI


class GroupAPI(WorkAPI):
    """企业微信 exmail.group 资源."""

    def create(self, **fields: Unpack[CreateBody]) -> StatusResponse:
        """接口英文名：create.

        该接口用于创建邮件群组。

        https://developer.work.weixin.qq.com/document/path/95510

        Args:
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id、group_name。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除邮件群组。

        https://developer.work.weixin.qq.com/document/path/97996

        Args:
            **fields: DeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(groupid="group_id")
    def get(self, *, group_id: str) -> GetResponse:
        """接口英文名：get.

        该接口用于获取邮件群组详情。

        https://developer.work.weixin.qq.com/document/path/97997

        Args:
            group_id: 邮件群组的邮箱地址，用作群组 ID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/exmail/group/get",
            params=GroupIdParams(group_id=group_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    @renamed_keywords(groupid="group_id")
    def search(self, *, fuzzy: int, group_id: Optional[str] = None) -> SearchResponse:
        """接口英文名：search.

        该接口用于模糊搜索邮件群组。

        https://developer.work.weixin.qq.com/document/path/97998

        Args:
            fuzzy: 搜索模式，1 表示模糊搜索，0 表示获取全部。
            group_id: 模糊搜索邮件群组时用于匹配邮箱地址的搜索词。

        Returns:
            SearchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/exmail/group/search",
            params=MailGroupSearchParams(fuzzy=fuzzy, group_id=group_id).to_payload(),
            result_processor=response_parser(SearchResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新邮件群组。

        https://developer.work.weixin.qq.com/document/path/97995

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
