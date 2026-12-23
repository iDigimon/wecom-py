"""Render the public WeCom API reference from tested endpoint contracts."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "tests/fixtures/contracts.jsonl"
INDEX = ROOT / "API.md"
ROLES = {"self-built": "自建", "customized": "代开发", "third-party": "第三方"}
SECTIONS = {
    "通讯录与应用消息": (
        "user",
        "department",
        "message",
        "media",
        "webhook",
        "cgi_bin",
    ),
    "身份与授权": (
        "service",
        "corp_group",
        "ai_bot",
        "open_hw",
        "mini_program",
        "sync",
    ),
    "企业与应用管理": (
        "agent",
        "auth",
        "corp",
        "batch",
        "contact_rule",
        "export",
        "id_convert",
        "tag",
        "ticket",
        "menu",
        "app_chat",
    ),
    "客户联系与客服": ("external_contact", "kf", "chat_data", "msg_audit"),
    "办公与行业应用": (
        "oa",
        "check_in",
        "hr",
        "school",
        "health",
        "report",
        "exmail",
        "todo",
    ),
    "文档与存储": ("we_doc", "we_drive", "doc_data"),
    "会议与通话": ("meeting", "living", "dial", "pstn_cc"),
    "服务与收款": (
        "advanced_api",
        "advanced_feature",
        "card",
        "license",
        "external_pay",
        "mini_app_pay",
        "pay_tool",
    ),
    "设备与安全": ("device_data", "hardware", "security"),
}


def load(source: Path) -> list[dict]:
    """Read the independently maintained protocol expectations.

    Args:
        source: UTF-8 JSON Lines file with one record per public method.

    Returns:
        Validated endpoint contracts.

    Raises:
        ValueError: A route is duplicated or lacks public interface metadata.
    """
    records = []
    identifiers = set()
    routes = set()
    for line in source.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        name = row["id"]
        key = (row["host"], row["method"], row["path"])
        if name in identifiers or key in routes:
            raise ValueError(f"Duplicate route or identifier: {name}")
        identifiers.add(name)
        routes.add(key)
        module = name.partition(".")[0]
        if not (
            row["host"] == "qyapi.weixin.qq.com"
            and row["method"] in {"GET", "POST"}
            and row["path"].startswith("/cgi-bin/")
            and row["resource"].startswith(f"api.{module}.")
            and row["source_url"].startswith(
                "https://developer.work.weixin.qq.com/document/path/"
            )
            and row["title"]
            and row["response"]
        ):
            raise ValueError(f"Incomplete protocol record: {name}")
        records.append(row)
    return records


def render(records: list[dict]) -> str:
    """Group public methods by use case and import path.

    Args:
        records: Validated contracts for the supported endpoints.

    Returns:
        Markdown reference with navigable module headings.

    Raises:
        ValueError: A module is missing from the navigation or appears twice.
    """
    groups = defaultdict(list)
    for row in records:
        groups[row["id"].partition(".")[0]].append(row)
    modules = [name for section in SECTIONS.values() for name in section]
    if set(groups) != set(modules) or len(modules) != len(groups):
        raise ValueError(
            f"Check API navigation for modules: {set(groups) ^ set(modules)}"
        )
    lines = [
        "# 企业微信接口索引",
        "",
        f"[安装与快速上手](README.md) · {len(groups)} 个模块 · {len(records)} 个接口",
        "",
        "按业务选择模块，点击接口名称可查看企业微信官方文档。表中的方法路径省略了 `wecom_py.api.` 前缀。",
        "",
        "例如，调用 `user.UserAPI.get` 时，从 `wecom_py.api.user` 导入 `UserAPI`，再调用 `UserAPI(client).get(user_id=...)`。异步调用从 `wecom_py.aio_api.user` 导入同名类，并在调用前加上 `await`。",
        "",
        "“受限身份”列仅列出明确不支持的应用身份。实际可访问的数据取决于企业授权和应用可见范围。",
        "",
        "| 业务 | 模块 | 接口数 |",
        "| --- | --- | ---: |",
    ]
    for title, names in SECTIONS.items():
        links = "、".join(f"[{name}](#{name})" for name in names)
        total = sum(len(groups[name]) for name in names)
        lines.append(f"| {title} | {links} | {total} |")
    for section, names in SECTIONS.items():
        lines.extend(["", f"## {section}"])
        for name in names:
            lines.extend(
                [
                    "",
                    f"### {name}",
                    "",
                    "| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |",
                    "| --- | --- | --- | --- | --- | --- |",
                ]
            )
            for row in sorted(groups[name], key=lambda r: r["id"]):
                denied = "、".join(ROLES[key] for key in row["unsupported"]) or "—"
                label = row["title"].replace("|", "／")
                resource = row["resource"].removeprefix("api.")
                lines.append(
                    f"| [{label}]({row['source_url']}) | `{resource}` | {row['auth']} | {denied} | "
                    f"`{row['response']}` | `{row['method']} {row['path']}` |"
                )
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    options = parser.parse_args()
    result = render(load(CONTRACTS))
    if options.check:
        if not INDEX.exists() or INDEX.read_text(encoding="utf-8") != result:
            raise SystemExit("Regenerate API.md using tools/generate_api_index.py")
    else:
        INDEX.write_text(result, encoding="utf-8")
