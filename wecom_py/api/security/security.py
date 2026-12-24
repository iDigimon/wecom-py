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

        查询跨度不能超过14天。

        https://developer.work.weixin.qq.com/document/path/98079

        Args:
            **fields: GetFileOperRecordBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。开始时间。
                end_time: 必填。结束时间，开始时间到结束时间的范围不能超过14天。
                user_id_list: 需要查询的文件操作者的userid，单次最多可以传`100`个用户，协议字段 userid_list。
                operation: 按文件操作类型和来源筛选记录。可传 type、source。
                cursor: 由企业微信后台返回，第一次调用可不填。
                limit: 限制返回的条数，最多设置为`1000`。

        Returns:
            GetFileOperRecordResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/get_file_oper_record",
            json=self._checked_body(
                GetFileOperRecordBody,
                fields,
                max_days=14,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetFileOperRecordResponse),
        )

    def get_screen_oper_record(
        self, **fields: Unpack[GetScreenOperRecordBody]
    ) -> GetScreenOperRecordResponse:
        """接口英文名：get_screen_oper_record.

        该接口用于查询成员的截屏及录屏操作记录。

        代开发应用、第三方应用暂不支持此接口。

        查询跨度不能超过14天。

        https://developer.work.weixin.qq.com/document/path/100128

        Args:
            **fields: GetScreenOperRecordBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。开始时间。
                end_time: 必填。结束时间，开始时间到结束时间的范围不能超过14天。
                user_id_list: 需要查询的截屏操作者的userid，单次最多可以传`100`个用户。
                    设置的userid需要在应用的可见范围内，协议字段 userid_list。
                department_id_list: 需要查询的截屏操作者部门的department_id，单次最多可以传`100`个部门id。
                    设置的department_id需要在应用的可见范围内。
                screen_shot_type: 截屏类别，1 聊天，2 通讯录，3 邮件，4 文件，5 日程，6 其他。省略时查询全部。
                cursor: 由企业微信后台返回，第一次调用可不填。
                limit: 限制返回的条数，最多设置为`1000`。

        Returns:
            GetScreenOperRecordResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/get_screen_oper_record",
            json=self._checked_body(
                GetScreenOperRecordBody,
                fields,
                max_days=14,
            ),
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
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetServerDomainIpResponse),
        )
