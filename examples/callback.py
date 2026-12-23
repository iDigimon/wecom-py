"""演示同机多进程共享票据，以及按应用和消息 ID 防止重复建单."""

import sqlite3
import time
from contextlib import closing
from pathlib import Path
from typing import Optional

from wecom_py.callback import Callback, TicketRecord
from wecom_py.callback.models import TextMessage
from wecom_py.callback.replies import TextReply
from wecom_py.callback.tickets import TicketKind, Update


class SQLiteTicketStore:
    """用独立短事务共享票据，仅供可信本地目录中的 SQLite 数据库使用."""

    def __init__(self, path: Path) -> None:
        """初始化存储，票据数据库须由部署方保护.

        Args:
            path: 仅服务帐号可访问的本地数据库路径。
        """
        self._path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute(
                "CREATE TABLE IF NOT EXISTS tickets ("
                "kind TEXT NOT NULL, receiver TEXT NOT NULL, "
                "value TEXT NOT NULL, issued INTEGER NOT NULL, "
                "PRIMARY KEY(kind,receiver))"
            )

    def get(self, kind: TicketKind, receiver: str) -> Optional[TicketRecord]:
        """按种类和接收方读取最新值.

        Args:
            kind: 票据种类。
            receiver: 套件或型号标识。

        Returns:
            未过期的票据，未命中时为 None。
        """
        with closing(sqlite3.connect(self._path, timeout=0.3)) as db:
            row = db.execute(
                "SELECT value,issued FROM tickets WHERE kind=? AND receiver=?",
                (kind, receiver),
            ).fetchone()
        if not row:
            return None
        record = TicketRecord(*row)
        return record if record.expires_at > time.time() else None

    def put(self, kind: TicketKind, receiver: str, record: TicketRecord) -> Update:
        """持有写锁期间完成比较和写入.

        Args:
            kind: 票据种类。
            receiver: 套件或型号标识。
            record: 新接收的票据。

        Returns:
            已保存、重复或旧推送。
        """
        with closing(sqlite3.connect(self._path, timeout=0.3)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT value,issued FROM tickets WHERE kind=? AND receiver=?",
                (kind, receiver),
            ).fetchone()
            result = record.compare(TicketRecord(*row) if row else None)
            if result == "saved":
                db.execute(
                    "INSERT OR REPLACE INTO tickets VALUES (?,?,?,?)",
                    (kind, receiver, record.value, record.issued_at),
                )
            return result


def register_orders(callback: Callback, path: Path) -> None:
    """注册文本消息处理函数，同一应用的同一消息只建一次工单.

    Args:
        callback: 已配置的企业回调组件。
        path: 受保护的业务数据库文件。
    """
    with closing(sqlite3.connect(path)) as db, db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS orders ("
            "id INTEGER PRIMARY KEY, corp TEXT NOT NULL, agent INTEGER NOT NULL, "
            "message TEXT NOT NULL, UNIQUE(corp,agent,message))"
        )

    @callback.on(TextMessage)
    def create_order(message: TextMessage) -> TextReply:
        """在同一事务中创建或读取工单.

        Args:
            message: 通过验签的文本消息。

        Returns:
            含相同工单号的被动回复。
        """
        key = (message.to_user_name, message.agent_id, message.msg_id)
        with closing(sqlite3.connect(path, timeout=0.5)) as db, db:
            db.execute(
                "INSERT INTO orders (corp,agent,message) VALUES (?,?,?) "
                "ON CONFLICT(corp,agent,message) DO NOTHING",
                key,
            )
            order = db.execute(
                "SELECT id FROM orders WHERE corp=? AND agent=? AND message=?", key
            ).fetchone()
        return TextReply(content=f"工单号 {order[0]}")
