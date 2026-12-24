"""企业注册接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.service.register import (
    GetRegisterCodeBody,
    GetRegisterCodeResponse,
    GetRegisterInfoBody,
    GetRegisterInfoResponse,
)
from .. import WorkAPI


class RegisterAPI(WorkAPI):
    """获取企业注册码并查询注册状态."""

    def get_register_code(
        self, **fields: Unpack[GetRegisterCodeBody]
    ) -> GetRegisterCodeResponse:
        """接口英文名：get_register_code.

        该接口用于获取注册码。

        https://developer.work.weixin.qq.com/document/path/90581

        Args:
            **fields: GetRegisterCodeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                template_id: 必填。推广包ID，最长为128个字节。在“-应用管理-推广二维码”，创建的推广码详情可查看。
                corp_name: 企业名称。
                admin_name: 管理员姓名。
                admin_mobile: 管理员手机号。
                state: 用户自定义的状态值。只支持英文字母和数字，最长为128字节。若指定该参数， 接口 及 会相应返回该字段值。
                follow_user: 跟进人的userid，必须是服务商所在企业的成员。
                    若配置该值，则由该注册码创建的企业，在服务商管理后台，该企业的报备记录会自动标注跟进人员为指定成员。

        Returns:
            GetRegisterCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_register_code",
            json=self._checked_body(GetRegisterCodeBody, fields),
            credential="provider",
            result_processor=response_parser(GetRegisterCodeResponse),
        )

    def get_register_info(
        self, **fields: Unpack[GetRegisterInfoBody]
    ) -> GetRegisterInfoResponse:
        """接口英文名：get_register_info.

        该接口用于查询注册状态。

        https://developer.work.weixin.qq.com/document/path/90582

        Args:
            **fields: GetRegisterInfoBody 定义的关键字参数。
                register_code: 必填。查询的注册码，register_code生成后的查询有效期为24小时。
                    仅支持 或者返回的register_code调用。

        Returns:
            GetRegisterInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_register_info",
            json=self._checked_body(GetRegisterInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetRegisterInfoResponse),
        )
