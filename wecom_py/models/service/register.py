"""企业注册的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse, max_utf8_bytes


class GetRegisterCodeBody(TypedDict, total=False):
    """获取注册码的 JSON 业务字段.

    Attributes:
        template_id: 推广包ID，最长为128个字节。在“-应用管理-推广二维码”，创建的推广码详情可查看，必填。
        corp_name: 企业名称。
        admin_name: 管理员姓名。
        admin_mobile: 管理员手机号。
        state: 用户自定义的状态值。只支持英文字母和数字，最长为128字节。若指定该参数， 接口 及 会相应返回该字段值。
        follow_user: 跟进人的userid，必须是服务商所在企业的成员。若配置该值，则由该注册码创建的企业，在服务商管理后台，该企业的报备记录会自动标注跟进人员为指定成员。
    """

    template_id: Required[Annotated[str, max_utf8_bytes(128)]]
    corp_name: str
    admin_name: str
    admin_mobile: str
    state: Annotated[str, max_utf8_bytes(128)]
    follow_user: str


class GetRegisterCodeResponse(StatusResponse):
    """获取注册码的返回字段.

    Attributes:
        register_code: 注册码，只能消费一次。
        expires_in: register_code有效期，生成链接需要在有效期内点击跳转。
    """

    register_code: Optional[str] = Field(None, description="注册码，只能消费一次")
    expires_in: Optional[StrictInt] = Field(
        None, description="register_code有效期，生成链接需要在有效期内点击跳转"
    )


class GetRegisterInfoBody(TypedDict, total=False):
    """查询注册状态的 JSON 业务字段.

    Attributes:
        register_code: 查询的注册码，register_code生成后的查询有效期为24小时。仅支持 或者返回的register_code调用，必填。
    """

    register_code: Required[str]


class GetRegisterInfoResponse(StatusResponse):
    """查询注册状态的返回字段.

    Attributes:
        corp_id: 企业的corpid，协议字段 corpid。
        contact_sync: 通讯录迁移的凭证信息。
        auth_user_info: 授权管理员的信息。
        state: 用户自定义的状态值，参数值由接口 获取注册码 指定。
        template_id: 推广包ID。
    """

    corp_id: Optional[str] = Field(None, alias="corpid", description="企业的corpid")
    contact_sync: Optional[JSONObject] = Field(None, description="通讯录迁移的凭证信息")
    auth_user_info: Optional[JSONObject] = Field(None, description="授权管理员的信息")
    state: Optional[str] = Field(
        None, description="用户自定义的状态值，参数值由接口 获取注册码 指定"
    )
    template_id: Optional[str] = Field(None, description="推广包ID")
