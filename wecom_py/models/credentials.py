"""企业微信 credentials 数据模型."""

import re
from typing import Annotated

from pydantic import Field

from ..core.models import BaseRequest, BaseResponse

# 使用 Python 的空白字符定义，与其他身份标识的 str.strip() 检查一致。
DownstreamCorpId = Annotated[str, Field(strict=True, pattern=re.compile(r"\S"))]
DownstreamAgentId = Annotated[int, Field(strict=True, gt=0)]


class SuiteTokenRequest(BaseRequest):
    """Suite Token Request 字段.

    Attributes:
        suite_id: 第三方应用的套件 ID，最短长度 1。
        suite_secret: 第三方应用的套件密钥，最短长度 1。
        suite_ticket: 当前套件的推送票据，最短长度 1。
    """

    suite_id: str = Field(min_length=1, description="第三方应用的套件 ID")
    suite_secret: str = Field(min_length=1, description="第三方应用的套件密钥")
    suite_ticket: str = Field(min_length=1, description="当前套件的推送票据")


class CorpAuthorizationRequest(BaseRequest):
    """Corp Authorization Request 字段.

    Attributes:
        auth_corp_id: 已授权的企业 ID，协议字段 auth_corpid，最短长度 1。
        permanent_code: 企业安装应用后的永久授权码，最短长度 1。
    """

    auth_corp_id: Annotated[
        str, Field(alias="auth_corpid", min_length=1, description="已授权的企业 ID")
    ]
    permanent_code: str = Field(min_length=1, description="企业安装应用后的永久授权码")


class DeviceTokenRequest(BaseRequest):
    """Device Token Request 字段.

    Attributes:
        device_sn: 设备序列号，最短长度 1。
        device_secret: 设备密钥，最短长度 1。
    """

    device_sn: str = Field(min_length=1, description="设备序列号")
    device_secret: str = Field(min_length=1, description="设备密钥")


class ModelTokenRequest(BaseRequest):
    """Model Token Request 字段.

    Attributes:
        model_id: 硬件型号 ID，最短长度 1。
        model_secret: 型号密钥，最短长度 1。
        model_ticket: 当前型号的推送票据，最短长度 1。
    """

    model_id: str = Field(min_length=1, description="硬件型号 ID")
    model_secret: str = Field(min_length=1, description="型号密钥")
    model_ticket: str = Field(min_length=1, description="当前型号的推送票据")


class BotTokenRequest(BaseRequest):
    """Bot Token Request 字段.

    Attributes:
        bot_id: 智能机器人 ID，最短长度 1。
        time: 签名的秒级时间戳。
        nonce: 签名随机串，最短长度 1。
        signature: 当前机器人的请求签名，最短长度 1。
    """

    bot_id: str = Field(min_length=1, description="智能机器人 ID")
    time: int = Field(description="签名的秒级时间戳")
    nonce: str = Field(min_length=1, description="签名随机串")
    signature: str = Field(min_length=1, description="当前机器人的请求签名")


class ProviderTokenRequest(BaseRequest):
    """Provider Token Request 字段.

    Attributes:
        corp_id: 服务商的企业 ID，协议字段 corpid，最短长度 1。
        provider_secret: 服务商的密钥，最短长度 1。
    """

    corp_id: Annotated[
        str, Field(alias="corpid", min_length=1, description="服务商的企业 ID")
    ]
    provider_secret: str = Field(min_length=1, description="服务商的密钥")


class ExpiringCredential(BaseResponse):
    """Expiring Credential 字段.

    Attributes:
        expires_in: 凭据的有效期（秒）。
    """

    expires_in: int = Field(strict=True, gt=0, description="凭据的有效期（秒）")


class SuiteTokenResponse(ExpiringCredential):
    """Suite Token Response 字段.

    Attributes:
        suite_access_token: 第三方应用或代开发模板凭据，最短长度 1。
    """

    suite_access_token: str = Field(
        min_length=1, description="第三方应用或代开发模板凭据"
    )


class ProviderTokenResponse(ExpiringCredential):
    """Provider Token Response 字段.

    Attributes:
        provider_access_token: 服务商凭据，最短长度 1。
    """

    provider_access_token: str = Field(min_length=1, description="服务商凭据")


class ModelTokenResponse(ExpiringCredential):
    """Model Token Response 字段.

    Attributes:
        model_access_token: 智能硬件型号凭据，最短长度 1。
    """

    model_access_token: str = Field(min_length=1, description="智能硬件型号凭据")


class DeviceTokenResponse(ExpiringCredential):
    """Device Token Response 字段.

    Attributes:
        device_access_token: 已授权设备凭据，最短长度 1。
    """

    device_access_token: str = Field(min_length=1, description="已授权设备凭据")


class BotTokenResponse(BaseResponse):
    """Bot Token Response 字段.

    Attributes:
        access_token: 智能机器人接口调用凭据，最短长度 1。
        expires_in: 凭据的有效期，默认一天（秒）。
    """

    access_token: str = Field(min_length=1, description="智能机器人接口调用凭据")
    expires_in: int = Field(
        86400, strict=True, gt=0, description="凭据的有效期，默认一天（秒）"
    )
