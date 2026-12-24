"""企业微信 service.school 接口."""

from ...core.responses import response_parser
from ...models.query import BoundedCodeParams
from ...models.service.school import GetUserInfo3rdResponse
from .. import WorkAPI


class SchoolAPI(WorkAPI):
    """企业微信 service.school 资源."""

    def get_user_info_3rd(self, *, code: str) -> GetUserInfo3rdResponse:
        """接口英文名：getuserinfo3rd.

        该接口用于获取家校访问用户身份。

        https://developer.work.weixin.qq.com/document/path/95790

        Args:
            code: 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfo3rdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/service/school/getuserinfo3rd",
            params=BoundedCodeParams(code=code).to_payload(),
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )
