"""描述路由的公开入口、身份边界和传输策略."""

from typing import Collection, Iterable, NamedTuple, Optional

DOWNSTREAM_SCOPES = {
    "self-built": "downstream",
    "customized": "customized-downstream",
}

TOKEN_PARAMS = {
    "corp": "access_token",
    "suite": "suite_access_token",
    "provider": "provider_access_token",
    "bot": "access_token",
    "model": "model_access_token",
    "device": "device_access_token",
    "downstream": "access_token",
}


CREDENTIAL_FIELDS = frozenset(TOKEN_PARAMS.values()) | {
    "key",
    "response_code",
    "corpsecret",
    "corp_secret",
    "secret",
    "permanent_code",
    "suite_ticket",
    "model_ticket",
    "pay_key",
    "suite_secret",
    "provider_secret",
    "device_secret",
    "model_secret",
}


def check_credential_fields(
    fields: Iterable[str], allowed: Collection[str] = ()
) -> None:
    """拒绝未在当前操作中声明的顶层凭据.

    Args:
        fields: 请求顶层字段名，不遍历业务对象内部。
        allowed: 当前入口显式声明的字段名。

    Raises:
        ValueError: 扩展字段与保留凭据名冲突。
    """
    if CREDENTIAL_FIELDS.intersection(fields).difference(allowed):
        raise ValueError("Use the client or a dedicated method for credentials")


class Identity(NamedTuple):
    """固定一次绑定的身份、凭据来源和默认取证类型.

    Attributes:
        scope: 用于业务权限检查的具体身份，下游按来源应用区分。
        role: 提供凭据的应用、套件或硬件角色。
        credential: 扩展路由默认使用的令牌种类。
    """

    scope: str
    role: str
    credential: str


class Operation(NamedTuple):
    """按协议路径索引的不可变操作声明.

    Attributes:
        method: HTTP 动词。
        resource: 从公开客户端到方法的属性路径。
        roles: 允许使用的身份或绑定状态。
        credential: 自动取证类型，为 None 时禁止自动取证。
        token_param: 令牌或临时凭据使用的协议参数名。
        retry: 是否可在开启重试后安全重放。
        dedicated: 是否必须使用专用方法。
        query: 参与查询参数构造的 Python 字段。
    """

    method: str
    resource: str
    roles: tuple[str, ...]
    credential: Optional[str]
    token_param: Optional[str]
    retry: bool
    dedicated: bool
    query: tuple[str, ...]

    def check(self, method: str, identity: str) -> None:
        """在取证前检查动词和当前身份.

        Args:
            method: 请求的 HTTP 动词。
            identity: 已绑定的调用身份。

        Raises:
            ValueError: 当前身份或动词不能执行该操作。
        """
        if method != self.method or identity not in self.roles:
            raise ValueError("Operation is unavailable for this method or identity")
