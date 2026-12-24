"""服务商家校应用配置及用户身份接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.query import BoundedCodeParams
from ...models.service.school import GetUserInfo3rdResponse, SetSchoolConfigBody
from .. import WorkAPI


class SchoolAPI(WorkAPI):
    """管理服务商家校应用配置及用户身份."""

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

    def set_school_config(
        self, **fields: Unpack[SetSchoolConfigBody]
    ) -> StatusResponse:
        """接口英文名：set_school_config.

        该接口用于设置企业相关配置。

        https://developer.work.weixin.qq.com/document/path/92821

        Args:
            **fields: SetSchoolConfigBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                follow_type: 是否可以扫码填写资料加入 2：关闭 1：打开。
                auto_subscribe: 家长是否静默关注，默认为false。
                close_hongbao_invite: 是否关闭邀请红包，默认为false。
                chat_create_mode: 班级群创建方式，目前支持“自动创建”或“手动创建”两种方式，取值范围： 0：自动创建，1：手动创建，
                    默认为0。
                manual_edit: 是否允许手工编辑通讯录，默认为false。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/set_school_config",
            json=wire_body(SetSchoolConfigBody, fields),
            result_processor=response_parser(StatusResponse),
        )
