"""企业微信 dial 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.responses import response_parser
from ..models.dial import GetDialRecordBody, GetDialRecordResponse
from . import WorkAPI


class DialAPI(WorkAPI):
    """企业微信 dial 资源."""

    def get_dial_record(
        self, **fields: Unpack[GetDialRecordBody]
    ) -> GetDialRecordResponse:
        """接口英文名：get_dial_record.

        该接口用于获取公费电话拨打记录。

        代开发应用、第三方应用暂不支持此接口。

        查询跨度不能超过30天。

        https://developer.work.weixin.qq.com/document/path/93662

        Args:
            **fields: GetDialRecordBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 查询的起始时间戳。
                end_time: 查询的结束时间戳。
                offset: 分页查询的偏移量。
                limit: 分页查询的每页大小,默认为100条，如该参数大于100则按100处理。

        Returns:
            GetDialRecordResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/dial/get_dial_record",
            json=wire_body(
                GetDialRecordBody,
                fields,
                max_days=30,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetDialRecordResponse),
        )
