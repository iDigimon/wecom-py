"""企业微信 advanced_api 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.advanced_api import (
    CancelOrderBody,
    CreateOrderBody,
    CreateOrderResponse,
    GetCorpBuyInfoBody,
    GetCorpBuyInfoResponse,
    GetOrderBody,
    GetOrderResponse,
    ListOrderBody,
    ListOrderResponse,
    SubmitPayBody,
    _check_archive_order,
)
from . import WorkAPI


class AdvancedApiAPI(WorkAPI):
    """企业微信 advanced_api 资源."""

    def cancel_order(self, **fields: Unpack[CancelOrderBody]) -> StatusResponse:
        """接口英文名：cancel_order.

        该接口用于取消订单。

        https://developer.work.weixin.qq.com/document/path/100298

        Args:
            **fields: CancelOrderBody 定义的关键字参数。
                order_id: 必填。订单id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/cancel_order",
            json=self._checked_body(CancelOrderBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def create_order(self, **fields: Unpack[CreateOrderBody]) -> CreateOrderResponse:
        """接口英文名：create_order.

        该接口用于为企业下单购买高级接口。

        advanced_api_type 为 1 时须提供 chat_archive_api，为 2 时须提供 doc_archive_api。

        https://developer.work.weixin.qq.com/document/path/100297

        Args:
            **fields: CreateOrderBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                custom_corp_id: 必填。客户企业id，协议字段 custom_corpid。
                buyer_user_id: 必填。下单人。服务商企业内成员的明文userid。
                    必须为服务商企业内具有“购买高级接口”或者“高级接口管理”权限的成员。最终也支持由其他人支付，协议字段 buyer_userid。
                advanced_api_type: 购买的高级接口类型。1：会话内容数据接口 2：文件内容存档接口。
                order_type: 订单类型。0-新购、1-增购、2-续期、3-升级。企业未购买过，默认新购。文件内容存档接口暂不支持升级类型订单。
                chat_archive_api: advanced_api_type 为 1 时必填。版本为 2 或 3，升级仅支持 3。
                    新购、增购和升级须指定 purchase_count。须含 edition。
                doc_archive_api: advanced_api_type 为 2 时必填。
                    新购和增购须指定 purchase_count，续期可省略人数。可传 purchase_count、take_effect_time。

        Returns:
            CreateOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/create_order",
            json=self._checked_body(
                CreateOrderBody,
                fields,
                check=_check_archive_order,
            ),
            credential="provider",
            result_processor=response_parser(CreateOrderResponse),
        )

    def get_corp_buy_info(
        self, **fields: Unpack[GetCorpBuyInfoBody]
    ) -> GetCorpBuyInfoResponse:
        """接口英文名：get_corp_buy_info.

        该接口用于获取企业已购信息。

        https://developer.work.weixin.qq.com/document/path/100302

        Args:
            **fields: GetCorpBuyInfoBody 定义的关键字参数。
                advanced_api_type: 必填。购买的高级接口类型，1：会话内容数据接口，2：文件内容存档接口。
                custom_corp_id: 必填。客户企业id，协议字段 custom_corpid。

        Returns:
            GetCorpBuyInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/get_corp_buy_info",
            json=self._checked_body(GetCorpBuyInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetCorpBuyInfoResponse),
        )

    def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于获取订单详情。

        https://developer.work.weixin.qq.com/document/path/100301

        Args:
            **fields: GetOrderBody 定义的关键字参数。
                order_id: 必填。订单id。

        Returns:
            GetOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/get_order",
            json=self._checked_body(GetOrderBody, fields),
            credential="provider",
            result_processor=response_parser(GetOrderResponse),
        )

    def list_order(self, **fields: Unpack[ListOrderBody]) -> ListOrderResponse:
        """接口英文名：list_order.

        该接口用于获取订单列表。

        start_time 和 end_time 须同时提供或同时省略。

        https://developer.work.weixin.qq.com/document/path/100300

        Args:
            **fields: ListOrderBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                advanced_api_type: 必填。购买的高级接口类型，1：会话内容数据接口，2：文件内容存档接口。
                custom_corp_id: 客户企业id，协议字段 custom_corpid。
                start_time: 开始时间,下单时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
                end_time: 结束时间,下单时间。可不填。但是不能单独指定该字段，start_time跟end_time必须同时指定。
                    查询出来的订单下单时间为[start_time, end_time)。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值1000，默认值500。

        Returns:
            ListOrderResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/list_order",
            json=self._checked_body(
                ListOrderBody,
                fields,
                together=("start_time", "end_time"),
            ),
            credential="provider",
            result_processor=response_parser(ListOrderResponse),
        )

    def submit_pay(self, **fields: Unpack[SubmitPayBody]) -> StatusResponse:
        """接口英文名：submit_pay.

        该接口用于使用余额支付订单。

        https://developer.work.weixin.qq.com/document/path/100299

        Args:
            **fields: SubmitPayBody 定义的关键字参数。
                payer_user_id: 必填。支付人，服务商企业内成员的明文userid，用于充值账户的流水记录。
                    必须为服务商企业内具有“购买高级接口”或者“高级接口管理”权限的成员，协议字段 payer_userid。
                order_id: 必填。要使用充值账户余额支付的订单id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/advanced_api/submit_pay",
            json=self._checked_body(SubmitPayBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )
