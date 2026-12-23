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

        https://developer.work.weixin.qq.com/document/path/93662

        Args:
            **fields: GetDialRecordBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetDialRecordResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/dial/get_dial_record",
            json=wire_body(GetDialRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetDialRecordResponse),
        )
