"""接入企业微信应用回调及套件、硬件型号票据推送."""

from typing import TYPE_CHECKING

from .tickets import MemoryTicketStore, TicketRecord, TicketStore

if TYPE_CHECKING:
    from ._dispatch import Callback, CallbackResponse

__all__ = [
    "Callback",
    "CallbackResponse",
    "MemoryTicketStore",
    "TicketRecord",
    "TicketStore",
]


def __getattr__(name: str):
    """按需导入回调组件，避免仅使用 Client 时加载加密库和所有回调模型.

    Args:
        name: 模块属性名称。

    Returns:
        回调组件或应答类型。

    Raises:
        AttributeError: 请求的名称未导出。
    """
    if name in ("Callback", "CallbackResponse"):
        from . import _dispatch

        return getattr(_dispatch, name)
    raise AttributeError(name)
