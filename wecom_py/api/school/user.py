"""家校用户身份与健康信息接口."""

from typing_extensions import Unpack

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.query import BoundedCodeParams, BoundedUserIdParams
from ...models.school.user import (
    GetHealthQrCodeBody,
    GetHealthQrCodeResponse,
    GetResponse,
    GetTeacherCustomizeHealthInfoBody,
    GetTeacherCustomizeHealthInfoResponse,
    GetUserInfoResponse,
)
from .. import WorkAPI


class UserAPI(WorkAPI):
    """查询家校用户身份、健康码和健康信息."""

    @renamed_keywords(userid="user_id")
    def get(self, *, user_id: str) -> GetResponse:
        """接口英文名：get.

        该接口用于读取学生或家长。

        https://developer.work.weixin.qq.com/document/path/92337

        Args:
            user_id: 要查询的学生或家长的 UserID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/user/get",
            allow_retry=True,
            params=BoundedUserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_health_qr_code(
        self, **fields: Unpack[GetHealthQrCodeBody]
    ) -> GetHealthQrCodeResponse:
        """接口英文名：get_health_qrcode.

        该接口用于获取企业成员健康码。

        https://developer.work.weixin.qq.com/document/path/96794

        Args:
            **fields: GetHealthQrCodeBody 定义的关键字参数。
                type: 必填。此处固定填1。
                user_ids: 必填。企业成员的userid列表，协议字段 userids。

        Returns:
            GetHealthQrCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/get_health_qrcode",
            json=self._checked_body(GetHealthQrCodeBody, fields),
            result_processor=response_parser(GetHealthQrCodeResponse),
        )

    def get_teacher_customize_health_info(
        self, **fields: Unpack[GetTeacherCustomizeHealthInfoBody]
    ) -> GetTeacherCustomizeHealthInfoResponse:
        """接口英文名：get_teacher_customize_health_info.

        该接口用于获取企业成员健康信息。

        https://developer.work.weixin.qq.com/document/path/96793

        Args:
            **fields: GetTeacherCustomizeHealthInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                date: 必填。具体某天的健康信息，最久只能拉取当前时间起13天前的数据。
                next_key: 上一次调用时返回的next_key，初次调用可以填"0"。
                limit: 每次拉取的数据量，默认值和最大值都为100。

        Returns:
            GetTeacherCustomizeHealthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/user/get_teacher_customize_health_info",
            json=self._checked_body(GetTeacherCustomizeHealthInfoBody, fields),
            result_processor=response_parser(GetTeacherCustomizeHealthInfoResponse),
        )

    def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo.

        该接口用于获取家校访问用户身份。

        https://developer.work.weixin.qq.com/document/path/95791

        Args:
            code: 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/getuserinfo",
            params=BoundedCodeParams(code=code).to_payload(),
            allow_retry=False,
            result_processor=response_parser(GetUserInfoResponse),
        )
