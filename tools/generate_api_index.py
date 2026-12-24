"""Render the public WeCom API reference from tested endpoint contracts."""

import argparse
import json
import re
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
        "contact_sync",
        "contact_export",
        "chat",
        "app_chat",
        "message",
        "media",
        "webhook",
    ),
    "身份与授权": (
        "auth",
        "ticket",
        "service",
        "corp_group",
        "ai_bot",
        "open_hw",
        "mini_program",
    ),
    "企业与应用管理": (
        "agent",
        "corp",
        "contact_rule",
        "id_convert",
        "tag",
        "menu",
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
    resources = set()
    for line in source.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        name = row["id"]
        key = (row["host"], row["method"], row["path"])
        resource = row["resource"]
        if name in identifiers or key in routes or resource in resources:
            raise ValueError(f"Duplicate route, resource or identifier: {name}")
        identifiers.add(name)
        routes.add(key)
        resources.add(resource)
        if not (
            row["host"] == "qyapi.weixin.qq.com"
            and row["method"] in {"GET", "POST"}
            and row["path"].startswith("/cgi-bin/")
            and re.fullmatch(r"api(?:\.[a-z]\w*)+\.[A-Z]\w*API\.[a-z]\w*", resource)
            and row["source_url"].startswith(
                "https://developer.work.weixin.qq.com/document/path/"
            )
            and row["title"]
            and row["response"]
        ):
            raise ValueError(f"Incomplete protocol record: {name}")
        records.append(row)
    return records


def callback_index() -> list[str]:
    """生成独立于出站 HTTP 路由的回调索引.

    Returns:
        接收分支、官方依据和被动回复类型的 Markdown 行。

    Raises:
        ValueError: 回调契约缺少样例或对应的回复类别。
    """

    def read_rows(name: str) -> dict[str, dict]:
        """读取以回调标识为键的清单.

        Args:
            name: 清单名称。

        Returns:
            每个标识对应的唯一记录。
        """
        path = CONTRACTS.with_name(f"callback_{name}.jsonl")
        result = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            key = row["id"]
            if key in result:
                raise ValueError(f"Duplicate callback {key}")
            result[key] = row
        return result

    def links(record: dict) -> str:
        """列出该分支的企业微信文档.

        Args:
            record: 回调或被动回复契约。

        Returns:
            以官方页面编号为文本的链接。
        """
        return "、".join(
            f"[{n}](https://developer.work.weixin.qq.com/document/path/{n})"
            for n in record["sources"]
        )

    inputs = read_rows("contracts")
    outputs = read_rows("replies")
    if inputs.keys() != read_rows("samples").keys() or {
        r["reply"] for r in inputs.values()
    } != {"none", *(r["reply"] for r in outputs.values())}:
        raise ValueError("Check callback contracts, samples and replies")
    documented = {k: v for k, v in inputs.items() if not v.get("compatibility_only")}
    roles = {**ROLES, "hardware": "型号"}
    groups = {"message": "普通回复", "none": "—", "card": "卡片更新"}
    lines = [
        "",
        "## 接收回调",
        "",
        "### callback",
        "",
        f"以下 {len(documented)} 个接收分支按协议标识和子类型列出。兼容拼写合并到同一模型。回调不计入出站接口数。",
        "",
        "从 `wecom_py.callback.models` 导入接收模型，使用 `callback.on(模型类)` 注册处理函数。应用消息按 `MsgType`、事件按 `Event`、套件指令按 `InfoType` 区分，末尾的子类型对应 `ChangeType`。未识别的应用事件使用 `UnknownEvent`。",
        "",
        "企业与套件回调采用 XML，硬件仅接收 JSON 型号票据。套件指令成功时返回 `success`，应用数据无回复时返回空正文。票据由 SDK 内置处理。型号票据的固定成功状态码和正文尚待核实，默认返回 HTTP 200 和空正文，可用 `model_ack` 指定正文。",
        "",
        "| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for key, row in documented.items():
        labels = "、".join(roles[r] for r in row["roles"])
        lines.append(
            f"| `{key}` | `{row['model']}` | {labels} | {groups[row['reply']]} | {links(row)} |"
        )
    lines.extend(
        [
            "",
            "#### 被动回复",
            "",
            "从 `wecom_py.callback.replies` 导入回复类。整卡更新使用 `UpdateTemplateCardReply(template_card=卡片对象)`，按钮更新仅限按钮交互、投票选择和多项选择型卡片。",
            "",
            "| 消息类型或卡片子类型 | 回复或卡片模型 | 类别 | 官方文档 |",
            "| --- | --- | --- | --- |",
        ]
    )
    for key, row in outputs.items():
        lines.append(
            f"| `{key}` | `{row['model']}` | {groups[row['reply']]} | {links(row)} |"
        )
    return lines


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
        # Stable route IDs can outlive the original Python module layout.
        groups[row["resource"].split(".", 2)[1]].append(row)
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
        "[接收回调与被动回复](#callback)",
        "",
        "按业务选择模块，点击接口名称可查看企业微信官方文档。表中的方法路径省略了 `wecom_py.api.` 前缀。",
        "",
        "例如，要获取商品图册列表，从 `wecom_py.api.external_contact.product` 导入 `ProductAPI`，调用 `ProductAPI(client).get_product_album_list()`。异步调用从 `wecom_py.aio_api.external_contact.product` 导入同名类，并在调用前加上 `await`。",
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
            for row in sorted(groups[name], key=lambda r: r["resource"]):
                denied = "、".join(ROLES[key] for key in row["unsupported"]) or "—"
                label = row["title"].replace("|", "／")
                resource = row["resource"].removeprefix("api.")
                lines.append(
                    f"| [{label}]({row['source_url']}) | `{resource}` | {row['auth']} | {denied} | "
                    f"`{row['response']}` | `{row['method']} {row['path']}` |"
                )
    lines.extend(callback_index())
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
