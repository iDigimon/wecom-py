"""共享客户端的会话绑定、配置检查和 JSON 请求分派."""

import inspect
import re
from operator import attrgetter
from typing import Any, Mapping, Optional, get_args

import httpx
from pydantic import BaseModel
from typing_extensions import TypedDict

from ._credentials import TokenManager
from ._field_names import _wire_names
from ._identity import HardwareSession, SuiteSession
from ._resources import Scope
from ._session import WorkSession
from .core import TokenStore
from .core.models import validate_json_object
from .core.operation import CREDENTIAL_FIELDS, check_credential_fields

_PATH = re.compile(r"/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*")


class Options(TypedDict, total=False):
    """共享的可选客户端参数.

    Attributes:
        timeout: 自建连接的超时秒数。
        max_retries: 安全读取的额外尝试次数，默认为零。
        token_store: 外部令牌存储，不能与 token_manager 同用。
        token_manager: 显式共享缓存和进行中的取证。
    """

    timeout: float
    max_retries: int
    token_store: Optional[TokenStore]
    token_manager: Optional[TokenManager]


def configure(pool_type, options):
    """严格区分两种 HTTPX 连接池，禁止传入内部绑定参数.

    Args:
        pool_type: 当前客户端的连接池类型。
        options: 调用方提供的公共配置。

    Returns:
        已转换为会话参数的配置副本。

    Raises:
        TypeError: 连接池类型不对或存在未知选项。
    """
    values = dict(options)
    pool = values.pop("http_client", None)
    if values.keys() - Options.__annotations__.keys():
        raise TypeError("Unexpected client option")
    if pool is not None and not isinstance(pool, pool_type):
        raise TypeError(f"Expected httpx.{pool_type.__name__}")
    if pool is not None and CREDENTIAL_FIELDS.intersection(pool.params):
        raise ValueError("Do not configure credentials on the HTTP client")
    values["http_client" if pool_type is httpx.Client else "async_http_client"] = pool
    return values


def require_binding(*values: str) -> None:
    """检查派生身份的必填标识和密钥.

    Args:
        *values: 必须是非空字符串的参数。

    Raises:
        ValueError: 缺少必要的身份信息。
    """
    if any(not isinstance(v, str) or not v.strip() for v in values):
        raise ValueError("Expected non-empty identity and credential values")


def bind_corp(
    parent: WorkSession, auth_corp_id: str, permanent_code: str
) -> SuiteSession:
    """借用套件的连接和凭据管理器绑定授权企业.

    Args:
        parent: 套件会话。
        auth_corp_id: 授权企业 ID。
        permanent_code: 该企业的永久授权码。

    Returns:
        独立保存授权目标的会话。
    """
    require_binding(auth_corp_id, permanent_code)
    suite = parent._require_role("third-party")
    return SuiteSession(
        suite_id=suite.suite_id,
        suite_secret=suite.suite_secret,
        suite_ticket=suite.suite_ticket,
        ticket_store=suite.ticket_store,
        auth_corp_id=auth_corp_id,
        permanent_code=permanent_code,
        _parent=parent,
    )


def bind_device(
    parent: WorkSession, device_sn: str, device_secret: str
) -> HardwareSession:
    """借用型号的连接和凭据管理器绑定设备.

    Args:
        parent: 型号会话。
        device_sn: 设备序列号。
        device_secret: 设备密钥。

    Returns:
        独立保存设备凭据的会话。
    """
    require_binding(device_sn, device_secret)
    model = parent._require_role("hardware")
    return HardwareSession(
        model_id=model.model_id,
        model_secret=model.model_secret,
        model_ticket=model.model_ticket,
        ticket_store=model.ticket_store,
        device_sn=device_sn,
        device_secret=device_secret,
        _parent=parent,
    )


def as_dict(data: Any) -> dict[str, Any]:
    """恢复 JSON 接口的协议字段及透传的扩展字段.

    Args:
        data: 已校验的响应。

    Returns:
        使用协议字段名的原始字典。
    """
    if isinstance(data, BaseModel):
        return data.model_dump(by_alias=True, exclude_unset=True)
    return data


def _arguments(call, fields):
    """将已声明的协议别名转换回资源参数.

    Args:
        call: 公开绑定的资源方法。
        fields: 协议字段。

    Returns:
        保留扩展字段的关键字参数。
    """
    params = inspect.signature(call).parameters
    allowed = set(params)
    if "fields" in params:
        schema = get_args(params["fields"].annotation)
        if len(schema) == 1 and hasattr(schema[0], "__required_keys__"):
            allowed.update(schema[0].__annotations__)
            for key, alias in _wire_names(schema[0]).items():
                if alias in fields and key != alias:
                    if key in fields:
                        raise ValueError("Duplicate field alias")
                    fields[key] = fields.pop(alias)
    check_credential_fields(fields, allowed)
    return fields


class BaseClient(Scope):
    """提供两种调用模式共用的配置和身份检查.

    Attributes:
        token_manager: 当前实例及其派生客户端共用的凭据管理器。
        token_store: 当前令牌管理器的存储。
    """

    @property
    def token_manager(self) -> TokenManager:
        """取得当前的取证协调器.

        Returns:
            当前客户端的令牌管理器。
        """
        return self._session.token_manager

    @property
    def token_store(self) -> TokenStore:
        """取得令牌存储.

        Returns:
            当前管理器的令牌存储。
        """
        return self._session.token_store

    def _dispatch(
        self,
        method: str,
        path: str,
        params: Optional[Mapping[str, Any]],
        json: Optional[Mapping[str, Any]],
        *,
        asynchronous: bool,
    ) -> Any:
        """在取证前解析已知操作并拦截不安全的扩展请求.

        Args:
            method: 仅允许 GET 和 POST。
            path: 无查询串的相对路径。
            params: 协议查询参数。
            json: JSON 对象。
            asynchronous: 选择异步传输。

        Returns:
            同步结果或用于等待该结果的异步调用。

        Raises:
            ValueError: 请求无效、身份不符或需要使用专用资源。
        """
        from ._generated.routes import RESERVED, ROUTES

        self._session._ensure_open()
        method = method.upper()
        if not _PATH.fullmatch(path) or method not in ("GET", "POST"):
            raise ValueError("Expected a canonical WeCom path and GET or POST")
        if method == "GET" and json is not None:
            raise ValueError("GET does not accept a JSON body")
        query = dict(params) if params is not None else {}
        body = validate_json_object(dict(json)) if json is not None else {}
        operation = ROUTES.get(path)
        check_credential_fields(query)
        if operation is None:
            check_credential_fields(body)
            if path.lower() in RESERVED:
                raise ValueError("Incorrect case in WeCom path")
            send = self._session.arequest if asynchronous else self._session.request
            return send(
                method,
                path,
                params=query,
                json=body if json is not None else None,
                credential=self._session.default_credential,
                allow_retry=False,
            )
        operation.check(method, self._session.identity)
        if operation.dedicated:
            raise ValueError(f"Use the dedicated {operation.resource} method")
        call = attrgetter(operation.resource)(self)
        if path.endswith("/jscode2session") and "grant_type" in query:
            if query.pop("grant_type") != "authorization_code":
                raise ValueError("Unexpected WeCom grant_type")
        if method == "POST" and (
            set(query) - set(operation.query) or set(operation.query).intersection(body)
        ):
            raise ValueError("Incorrect query or body fields")
        return call(**_arguments(call, {**body, **query}))
