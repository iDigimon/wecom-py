"""应用许可状态与自动激活策略的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONObject, StatusResponse


class GetAppLicenseInfoBody(TypedDict, total=False):
    """获取应用的接口许可状态的 JSON 业务字段.

    Attributes:
        corp_id: 企业id，协议字段 corpid，必填。
        suite_id: 套件id，必填。
        app_id: 旧的多应用套件中的应用id，新开发者请忽略，协议字段 appid。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    suite_id: Required[str]
    app_id: Annotated[int, Field(alias="appid")]


class GetAppLicenseInfoResponse(StatusResponse):
    """获取应用的接口许可状态的返回字段.

    Attributes:
        license_status: license检查开启状态。
        trail_info: 应用license试用期信息。
        license_check_time: 接口开启拦截校验时间。
    """

    license_status: Optional[StrictInt] = Field(None, description="license检查开启状态")
    trail_info: Optional[JSONObject] = Field(None, description="应用license试用期信息")
    license_check_time: Optional[StrictInt] = Field(
        None, description="接口开启拦截校验时间"
    )


class GetAutoActiveStatusBody(TypedDict, total=False):
    """查询企业的许可自动激活状态的 JSON 业务字段.

    Attributes:
        corp_id: 查询的企业corpid。要求服务商为企业购买过接口许可才有查询结果，协议字段 corpid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]


class GetAutoActiveStatusResponse(StatusResponse):
    """查询企业的许可自动激活状态的返回字段.

    Attributes:
        auto_active_status: 许可自动激活状态。
    """

    auto_active_status: Optional[StrictInt] = Field(
        None, description="许可自动激活状态"
    )


class SetAutoActiveStatusBody(TypedDict, total=False):
    """设置企业的许可自动激活状态的 JSON 业务字段.

    Attributes:
        corp_id: 企业corpid，要求服务商为企业购买过接口许可，购买指支付完成，购买并退款成功包括在内，协议字段 corpid，必填。
        auto_active_status: 许可自动激活状态。0：关闭，1：打开，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    auto_active_status: Required[BinaryFlag]


class SupportPolicyQueryBody(TypedDict, total=False):
    """民生优惠条件查询的 JSON 业务字段.

    Attributes:
        corp_id: 企业id，支持加密和非加密的corpid，协议字段 corpid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]


class SupportPolicyQueryResponse(StatusResponse):
    """民生优惠条件查询的返回字段.

    Attributes:
        query_result: 查询结果。
        unsatisfied_reason: 被查询企业不符合减免条件的原因对应的错误码列表。
    """

    query_result: Optional[StrictInt] = Field(None, description="查询结果")
    unsatisfied_reason: Optional[list[StrictInt]] = Field(
        None, description="被查询企业不符合减免条件的原因对应的错误码列表"
    )
