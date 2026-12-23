"""按票据种类和接收身份原子更新企业微信 Ticket."""

import time
from dataclasses import dataclass, field
from threading import Lock
from typing import Literal, Optional, Protocol

from wecom_py.exceptions import TicketError

TicketKind = Literal["suite_ticket", "model_ticket"]
Update = Literal["saved", "duplicate", "stale"]
LIFETIME = 1800


@dataclass(frozen=True)
class TicketRecord:
    """一张已验签的票据及其有效期.

    Attributes:
        value: 非空票据，最多 512 个 UTF-8 字节。
        issued_at: 事件中的 Unix 秒时间戳。
        expires_at: 票据失效时间，Unix 秒。
    """

    value: str = field(repr=False)
    issued_at: int

    @property
    def expires_at(self) -> int:
        """计算到期时间，重投不会延长有效期.

        Returns:
            签发时间加 30 分钟。
        """
        return self.issued_at + LIFETIME

    def validate(self) -> None:
        """检查票据内容和签发时间，允许五分钟的时钟偏差.

        Raises:
            TicketError: 票据无效、过期或时间异常。
        """
        now = time.time()
        if (
            not self.value.strip()
            or len(self.value.encode()) > 512
            or self.issued_at > now + 300
            or self.expires_at <= now
        ):
            raise TicketError("Invalid or expired callback ticket")

    def compare(self, current: Optional["TicketRecord"]) -> Update:
        """在存储事务内决定是否可以替换记录.

        Args:
            current: 同一身份的已有票据。

        Returns:
            saved 表示应写入，duplicate 和 stale 表示保留原值。

        Raises:
            TicketError: 票据时间异常或同秒出现不同内容。
        """
        self.validate()
        if current is None or self.issued_at > current.issued_at:
            return "saved"
        if self.issued_at < current.issued_at:
            return "stale"
        if self.value != current.value:
            raise TicketError("Conflicting callback tickets")
        return "duplicate"


class TicketStore(Protocol):
    """票据后端，比较和写入必须是同一个原子操作."""

    def get(self, kind: TicketKind, receiver: str) -> Optional[TicketRecord]:
        """读取当前票据.

        Args:
            kind: 套件或型号票据种类。
            receiver: 套件、模板或型号标识。

        Returns:
            有效记录，未命中或已过期时返回 None。
        """
        ...

    def put(self, kind: TicketKind, receiver: str, record: TicketRecord) -> Update:
        """在同一事务内按 TicketRecord.compare 的结果写入.

        Args:
            kind: 票据种类。
            receiver: 接收身份。
            record: 待保存的票据。

        Returns:
            保存、重复或早于已有记录的结果。
        """
        ...


class MemoryTicketStore:
    """单进程内供同步和异步调用共享的线程安全票据存储."""

    def __init__(self) -> None:
        """初始化空存储."""
        self._lock = Lock()
        self._records: dict[tuple[TicketKind, str], TicketRecord] = {}

    def get(self, kind: TicketKind, receiver: str) -> Optional[TicketRecord]:
        """取得尚未过期的票据.

        Args:
            kind: 票据种类。
            receiver: 接收身份。

        Returns:
            当前有效记录，未命中时返回 None。
        """
        with self._lock:
            key = (kind, receiver)
            item = self._records.get(key)
            if item is not None and item.expires_at <= time.time():
                del self._records[key]
                return None
            return item

    def put(self, kind: TicketKind, receiver: str, record: TicketRecord) -> Update:
        """仅在新票据有效且较新时写入.

        Args:
            kind: 票据种类。
            receiver: 接收身份。
            record: 待更新的记录。

        Returns:
            原子比较结果。
        """
        with self._lock:
            key = (kind, receiver)
            result = record.compare(self._records.get(key))
            if result == "saved":
                self._records[key] = record
            return result


def read_ticket(store: TicketStore, kind: TicketKind, receiver: str) -> str:
    """读取并复核外部票据，屏蔽后端异常中的敏感值.

    Args:
        store: 共享票据存储。
        kind: 票据种类。
        receiver: 接收身份。

    Returns:
        可用于换取令牌的票据。

    Raises:
        TicketError: 无有效票据或存储不可用。
    """
    try:
        record = store.get(kind, receiver)
        if record is not None:
            record.validate()
            return record.value
    except Exception:
        raise TicketError("Could not read a valid callback ticket") from None
    raise TicketError("No current callback ticket")


def save_ticket(
    store: TicketStore, kind: TicketKind, receiver: str, record: TicketRecord
) -> Update:
    """写入票据，阻止未确认的写操作返回成功.

    Args:
        store: 共享票据存储。
        kind: 票据种类。
        receiver: 接收身份。
        record: 已验签的票据记录。

    Returns:
        存储确认的写入结果。

    Raises:
        TicketError: 写入失败或票据无效。
    """
    record.validate()
    try:
        outcome = store.put(kind, receiver, record)
        if outcome in ("saved", "stale", "duplicate"):
            return outcome
    except Exception:
        raise TicketError("Could not save callback ticket") from None
    raise TicketError("Unconfirmed callback ticket update")
