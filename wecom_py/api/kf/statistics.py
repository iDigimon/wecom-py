"""客服数据统计接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.kf.statistics import (
    GetCorpStatisticBody,
    GetCorpStatisticResponse,
    GetServicerStatisticBody,
    GetServicerStatisticResponse,
    GetStatisticBody,
    GetStatisticResponse,
)
from .. import WorkAPI


class StatisticsAPI(WorkAPI):
    """查询客服、企业及接待人员的统计数据."""

    def get_corp_statistic(
        self, **fields: Unpack[GetCorpStatisticBody]
    ) -> GetCorpStatisticResponse:
        """接口英文名：get_corp_statistic.

        该接口用于获取「客户数据统计」企业汇总数据。

        https://developer.work.weixin.qq.com/document/path/95489

        Args:
            **fields: GetCorpStatisticBody 定义的关键字参数。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                start_time: 必填。起始日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                end_time: 必填。结束日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。

        Returns:
            GetCorpStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_corp_statistic",
            json=self._checked_body(GetCorpStatisticBody, fields),
            result_processor=response_parser(GetCorpStatisticResponse),
        )

    def get_servicer_statistic(
        self, **fields: Unpack[GetServicerStatisticBody]
    ) -> GetServicerStatisticResponse:
        """接口英文名：get_servicer_statistic.

        该接口用于获取「客户数据统计」接待人员明细数据。

        https://developer.work.weixin.qq.com/document/path/95490

        Args:
            **fields: GetServicerStatisticBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                start_time: 必填。起始日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                end_time: 必填。结束日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                servicer_user_id: 接待人员的userid。
                    第三方应用为密文userid，即open_userid，协议字段 servicer_userid。

        Returns:
            GetServicerStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_servicer_statistic",
            json=self._checked_body(GetServicerStatisticBody, fields),
            result_processor=response_parser(GetServicerStatisticResponse),
        )

    def get_statistic(self, **fields: Unpack[GetStatisticBody]) -> GetStatisticResponse:
        """接口英文名：get_statistic.

        该接口用于获取客服数据统计。

        https://developer.work.weixin.qq.com/document/path/99367

        Args:
            **fields: GetStatisticBody 定义的关键字参数。
                start_time: 必填。起始日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                end_time: 必填。结束日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。

        Returns:
            GetStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_statistic",
            json=self._checked_body(GetStatisticBody, fields),
            result_processor=response_parser(GetStatisticResponse),
        )
