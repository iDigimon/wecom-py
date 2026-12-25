"""按身份解析资源名称，首次访问具体方法时绑定对应的业务实现."""

from importlib import import_module
from inspect import iscoroutinefunction
from types import MappingProxyType
from typing import TYPE_CHECKING, Mapping, NamedTuple

from ._session import WorkSession


class ResourceSpec(NamedTuple):
    """由同步接口声明生成的资源目录项，两种调用模式共用.

    Attributes:
        module: api 或 aio_api 包下的模块路径，纯目录为空字符串。
        resource: 资源实现类名，纯目录为空字符串。
        methods: 该身份允许访问的方法名。
        children: 子资源名称到下一级目录项的映射。
        results: 返回类型依赖身份的分页方法及其响应模型名。
    """

    module: str = ""
    resource: str = ""
    methods: tuple[str, ...] = ()
    children: Mapping[str, "ResourceSpec"] = MappingProxyType({})
    results: Mapping[str, str] = MappingProxyType({})


def _page_method(method, result):
    """为成员分页方法标明当前身份实际返回的模型，保持原方法的校验和解析.

    Args:
        method: 已绑定具体会话的分页方法。
        result: 当前身份对应的返回类型。

    Returns:
        具有精确注解、原始说明及正确等待方式的可调用对象。
    """

    def read(**fields):
        """同步读取成员分页.

        Args:
            **fields: ListIdBody 定义的可选游标和分页大小。

        Returns:
            当前身份可读的成员分页。
        """
        return method(**fields)

    async def aread(**fields):
        """异步读取成员分页.

        Args:
            **fields: ListIdBody 定义的可选游标和分页大小。

        Returns:
            当前身份可读的成员分页。
        """
        return await method(**fields)

    call = aread if iscoroutinefunction(method) else read
    call.__name__ = method.__name__
    call.__qualname__ = method.__qualname__
    call.__doc__ = method.__doc__
    call.__annotations__ = {**method.__annotations__, "return": result}
    return call


class Scope:
    """按注册表提供客户端或资源的即时子项，缓存仅随当前实例存在."""

    _spec: ResourceSpec
    _package: str

    def __init__(self, session: WorkSession) -> None:
        """绑定会话，不导入业务模块或创建连接.

        Args:
            session: 当前调用身份的会话。
        """
        self._session = session

    def __dir__(self) -> list[str]:
        """列出已声明的属性、可用子资源和方法，不触发绑定.

        Returns:
            包含当前身份的可用接口在内的属性名称。
        """
        return sorted(
            set(super().__dir__()).union(self._spec.methods, self._spec.children)
        )

    # 静态检查仅使用生成的身份声明，避免接受未声明的属性。
    if not TYPE_CHECKING:

        def __getattr__(self, name: str) -> object:
            """按白名单解析并缓存当前实例首次访问的资源或方法.

            Args:
                name: 单层资源名或方法名。

            Returns:
                仅绑定当前会话的子资源或可调用方法。

            Raises:
                AttributeError: 名称不存在或当前身份不提供该入口。
            """
            if name.startswith("_"):
                raise AttributeError(name)
            spec = self._spec
            child = spec.children.get(name)
            if child is not None:
                value = _View(self._session, self._package, child)
            elif name in spec.methods:
                module = import_module(f".{self._package}.{spec.module}", __package__)
                instance = self.__dict__.get("_instance")
                if instance is None:
                    resource = getattr(module, spec.resource)
                    instance = self.__dict__.setdefault(
                        "_instance", resource(self._session)
                    )
                value = getattr(instance, name)
                if name in spec.results:
                    value = _page_method(value, getattr(module, spec.results[name]))
            else:
                raise AttributeError(name)
            # 并发首次访问时，所有调用方都取得最先写入的对象。
            return self.__dict__.setdefault(name, value)


class _View(Scope):
    """在同一会话中沿目录向下解析，子资源不持有上级引用."""

    def __init__(self, session: WorkSession, package: str, spec: ResourceSpec) -> None:
        """绑定子资源，保留调用模式和权限范围.

        Args:
            session: 当前身份的会话。
            package: 同步或异步资源实现所在的包名。
            spec: 当前身份可见的资源目录项。
        """
        super().__init__(session)
        self._package = package
        self._spec = spec
