"""客户联系商品图册接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.external_contact.product import (
    AddProductAlbumBody,
    AddProductAlbumResponse,
    DeleteProductAlbumBody,
    GetProductAlbumBody,
    GetProductAlbumListBody,
    GetProductAlbumListResponse,
    GetProductAlbumResponse,
    UpdateProductAlbumBody,
)
from .. import WorkAPI


class ProductAPI(WorkAPI):
    """管理客户联系商品图册."""

    def add_product_album(
        self, **fields: Unpack[AddProductAlbumBody]
    ) -> AddProductAlbumResponse:
        """接口英文名：add_product_album.

        该接口用于创建商品图册。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: AddProductAlbumBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                description: 必填。商品的名称、特色等;不超过300个字。
                price: 必填。商品的价格，单位为分；最大不超过5万元。
                attachments: 必填。附件类型，仅支持image，最多不超过9个附件。每项可传 type、image。
                product_sn: 商品编码；不超过128个字节；只能输入数字和字母。

        Returns:
            AddProductAlbumResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_product_album",
            json=self._checked_body(AddProductAlbumBody, fields),
            result_processor=response_parser(AddProductAlbumResponse),
        )

    def delete_product_album(
        self, **fields: Unpack[DeleteProductAlbumBody]
    ) -> StatusResponse:
        """接口英文名：delete_product_album.

        该接口用于删除商品图册。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: DeleteProductAlbumBody 定义的关键字参数。
                product_id: 必填。商品id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/delete_product_album",
            json=self._checked_body(DeleteProductAlbumBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_product_album(
        self, **fields: Unpack[GetProductAlbumBody]
    ) -> GetProductAlbumResponse:
        """接口英文名：get_product_album.

        该接口用于获取商品图册。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: GetProductAlbumBody 定义的关键字参数。
                product_id: 必填。商品id。

        Returns:
            GetProductAlbumResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_product_album",
            json=self._checked_body(GetProductAlbumBody, fields),
            result_processor=response_parser(GetProductAlbumResponse),
        )

    def get_product_album_list(
        self, **fields: Unpack[GetProductAlbumListBody]
    ) -> GetProductAlbumListResponse:
        """接口英文名：get_product_album_list.

        该接口用于获取商品图册列表。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: GetProductAlbumListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

        Returns:
            GetProductAlbumListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_product_album_list",
            json=wire_body(GetProductAlbumListBody, fields),
            result_processor=response_parser(GetProductAlbumListResponse),
        )

    def update_product_album(
        self, **fields: Unpack[UpdateProductAlbumBody]
    ) -> StatusResponse:
        """接口英文名：update_product_album.

        该接口用于编辑商品图册。

        https://developer.work.weixin.qq.com/document/path/95096

        Args:
            **fields: UpdateProductAlbumBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                product_id: 必填。商品id。
                description: 商品的名称、特色等;不超过300个字。
                price: 商品的价格，单位为分；最大不超过5万元。
                product_sn: 商品编码；不超过128个字节；只能输入数字和字母。
                attachments: 附件类型，仅支持image，最多不超过9个附件。每项可传 type、image。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/update_product_album",
            json=self._checked_body(UpdateProductAlbumBody, fields),
            result_processor=response_parser(StatusResponse),
        )
