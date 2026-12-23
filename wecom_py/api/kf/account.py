"""企业微信 kf.account 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.kf.account import (
    AddBody,
    AddResponse,
    DelBody,
    ListBody,
    ListResponse,
    UpdateBody,
)
from .. import WorkAPI


class AccountAPI(WorkAPI):
    """企业微信 kf.account 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加客服账号。

        https://developer.work.weixin.qq.com/document/path/94662

        Args:
            **fields: AddBody 定义的关键字参数。
                name: 必填。客服名称不多于16个字符。
                media_id: 必填。客服头像临时素材。可以调用接口获取。不多于128个字节。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/account/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除客服账号。

        https://developer.work.weixin.qq.com/document/path/94663

        Args:
            **fields: DelBody 定义的关键字参数。
                open_kf_id: 必填。客服账号ID。不多于64字节，协议字段 open_kfid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/account/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取客服账号列表。

        https://developer.work.weixin.qq.com/document/path/94661

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                offset: 分页，偏移量, 默认为0。
                limit: 分页，预期请求的数据量，默认为100，取值范围 1 ~ 100。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/account/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于修改客服账号。

        https://developer.work.weixin.qq.com/document/path/94664

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_kf_id: 必填。要修改的客服账号ID。不多于64字节，协议字段 open_kfid。
                name: 新的客服名称，如不需要修改可不填。不多于16个字符。
                media_id: 新的客服头像临时素材，如不需要修改可不填。可以调用接口获取。不多于128个字节。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/account/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
