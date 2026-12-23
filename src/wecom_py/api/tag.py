"""企业微信 tag 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.query import TagIdParams
from ..models.tag import (
    AddTagUsersBody,
    CreateBody,
    CreateResponse,
    DelTagUsersBody,
    GetResponse,
    ListResponse,
    TagUsersResponse,
    UpdateBody,
)
from . import WorkAPI


class TagAPI(WorkAPI):
    """企业微信 tag 资源."""

    def add_tag_users(self, **fields: Unpack[AddTagUsersBody]) -> TagUsersResponse:
        """接口英文名：addtagusers.

        该接口用于增加标签成员。

        https://developer.work.weixin.qq.com/document/path/90214

        Args:
            **fields: AddTagUsersBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 tag_id。

        Returns:
            TagUsersResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/addtagusers",
            json=self._checked_body(AddTagUsersBody, fields),
            result_processor=response_parser(TagUsersResponse),
        )

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建标签。

        https://developer.work.weixin.qq.com/document/path/90210

        Args:
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 tag_name。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(tagid="tag_id")
    def delete(self, *, tag_id: int) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除标签。

        https://developer.work.weixin.qq.com/document/path/90212

        Args:
            tag_id: 待操作的通讯录标签 ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/tag/delete",
            params=TagIdParams(tag_id=tag_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    def del_tag_users(self, **fields: Unpack[DelTagUsersBody]) -> TagUsersResponse:
        """接口英文名：deltagusers.

        该接口用于删除标签成员。

        https://developer.work.weixin.qq.com/document/path/90215

        Args:
            **fields: DelTagUsersBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 tag_id。

        Returns:
            TagUsersResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/deltagusers",
            json=self._checked_body(DelTagUsersBody, fields),
            result_processor=response_parser(TagUsersResponse),
        )

    @renamed_keywords(tagid="tag_id")
    def get(self, *, tag_id: int) -> GetResponse:
        """接口英文名：get.

        该接口用于获取标签成员。

        https://developer.work.weixin.qq.com/document/path/90213

        Args:
            tag_id: 待操作的通讯录标签 ID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/tag/get",
            params=TagIdParams(tag_id=tag_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def list(self) -> ListResponse:
        """接口英文名：list.

        该接口用于获取标签列表。

        https://developer.work.weixin.qq.com/document/path/90216

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET", "/cgi-bin/tag/list", result_processor=response_parser(ListResponse)
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新标签名字。

        https://developer.work.weixin.qq.com/document/path/90211

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 tag_id、tag_name。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
