"""企业微信 security.security 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.security.security import (
    GetFileOperRecordBody,
    GetFileOperRecordResponse,
    GetScreenOperRecordBody,
    GetScreenOperRecordResponse,
    GetServerDomainIpResponse,
)
from .. import WorkAPI


class SecurityAPI(WorkAPI):
    """企业微信 security.security 资源."""

    def get_file_oper_record(
        self, **fields: Unpack[GetFileOperRecordBody]
    ) -> GetFileOperRecordResponse:
        """接口英文名：get_file_oper_record.

        该接口用于查询成员的文件操作记录。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98079

        Args:
            **fields: GetFileOperRecordBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            GetFileOperRecordResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/get_file_oper_record",
            json=self._checked_body(GetFileOperRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetFileOperRecordResponse),
        )

    def get_screen_oper_record(
        self, **fields: Unpack[GetScreenOperRecordBody]
    ) -> GetScreenOperRecordResponse:
        """接口英文名：get_screen_oper_record.

        该接口用于查询成员的截屏及录屏操作记录。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/100128

        Args:
            **fields: GetScreenOperRecordBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            GetScreenOperRecordResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/get_screen_oper_record",
            json=self._checked_body(GetScreenOperRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetScreenOperRecordResponse),
        )

    def get_server_domain_ip(self) -> GetServerDomainIpResponse:
        """接口英文名：get_server_domain_ip.

        该接口用于获取企业微信域名IP信息。

        https://developer.work.weixin.qq.com/document/path/100079

        Returns:
            GetServerDomainIpResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/security/get_server_domain_ip",
            result_processor=response_parser(GetServerDomainIpResponse),
        )
