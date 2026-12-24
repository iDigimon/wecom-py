"""Render the public WeCom API reference from tested endpoint contracts."""

import argparse
import ast
import json
import re
from collections import defaultdict
from functools import cache
from importlib.util import resolve_name
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "tests/fixtures/contracts.jsonl"
INDEX = ROOT / "API.md"
ROLES = {"self-built": "自建", "customized": "代开发", "third-party": "第三方"}
SECTIONS = {
    "通讯录与应用消息": {
        "user": "成员",
        "department": "部门",
        "contact_sync": "通讯录同步",
        "contact_export": "通讯录导出",
        "chat": "个人聊天",
        "app_chat": "应用群聊",
        "message": "应用消息",
        "media": "素材",
        "webhook": "群机器人",
    },
    "身份与授权": {
        "auth": "应用凭据与用户身份",
        "ticket": "签名票据",
        "service": "服务商与第三方应用",
        "corp_group": "上下游与企业互联",
        "ai_bot": "智能机器人",
        "open_hw": "智能硬件",
        "mini_program": "小程序登录",
    },
    "企业与应用管理": {
        "agent": "应用管理",
        "corp": "企业信息",
        "contact_rule": "通讯录查看权限",
        "id_convert": "标识转换",
        "tag": "通讯录标签",
        "menu": "应用菜单",
    },
    "客户联系与客服": {
        "external_contact": "客户联系",
        "kf": "微信客服",
        "chat_data": "数据与智能专区",
        "msg_audit": "会话内容存档",
    },
    "办公与行业应用": {
        "oa": "审批、日程与办公",
        "check_in": "打卡",
        "hr": "员工花名册",
        "school": "家校沟通",
        "health": "健康上报",
        "report": "网格与上报",
        "exmail": "企业邮箱",
        "todo": "待办",
    },
    "文档与存储": {
        "we_doc": "文档与智能表格",
        "we_drive": "微盘",
        "doc_data": "文件内容存档",
    },
    "会议与通话": {
        "meeting": "会议与网络研讨会",
        "living": "直播",
        "dial": "公费电话",
        "pstn_cc": "紧急语音通知",
    },
    "服务与收款": {
        "advanced_api": "高级接口",
        "advanced_feature": "高级功能申请",
        "card": "电子发票",
        "license": "接口许可",
        "external_pay": "对外收款",
        "mini_app_pay": "小程序收款",
        "pay_tool": "服务商收款",
    },
    "设备与安全": {
        "device_data": "门禁与考勤数据",
        "hardware": "硬件参数与打卡",
        "security": "企业安全",
    },
}
DOC_ROOT = "https://developer.work.weixin.qq.com/document/path/"
CALLBACK_SECTIONS = {
    "message": "应用消息",
    "event": "应用事件",
    "suite": "套件与模板指令",
    "model": "硬件型号票据",
}


@cache
def declarations(module: str) -> tuple[dict[str, str], dict[str, str]]:
    """定位资源方法和响应类在源码中的声明.

    Args:
        module: 以 wecom_py 开头的模块全名。

    Returns:
        类和方法的相对源码链接，以及导入名称到定义模块的映射。
    """
    path = module.replace(".", "/") + ".py"
    tree = ast.parse((ROOT / path).read_text(encoding="utf-8"))
    locations = {}
    imports = {}
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            origin = resolve_name(
                "." * node.level + (node.module or ""), module.rpartition(".")[0]
            )
            for item in node.names:
                imports[item.asname or item.name] = origin
        elif isinstance(node, ast.ClassDef):
            locations[node.name] = f"{path}#L{node.lineno}"
            for method in node.body:
                # The implementation follows the overloads and carries the docstring.
                if isinstance(method, ast.FunctionDef):
                    locations[f"{node.name}.{method.name}"] = f"{path}#L{method.lineno}"
    return locations, imports


def source_links(row: dict) -> tuple[str, str]:
    """按资源的实际导入定位同名响应类和方法说明.

    Args:
        row: 包含资源路径和响应类型的接口契约。

    Returns:
        方法与返回类型两列的 Markdown。纯字节响应没有模型链接。

    Raises:
        KeyError: 契约引用的方法或响应模型没有对应的声明。
    """
    module, cls, method = row["resource"].rsplit(".", 2)
    locations, imports = declarations("wecom_py." + module)
    target = locations[f"{cls}.{method}"]
    resource = row["resource"].removeprefix("api.")
    response = row["response"]
    result = f"`{response}`"
    if response != "bytes":
        model = response.removeprefix("Union[bytes, ").removesuffix("]")
        models, _ = declarations(imports[model])
        result = f"[{result}]({models[model]})"
    return f"[`{resource}`]({target})", result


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
            and re.fullmatch(re.escape(DOC_ROOT) + r"[1-9][0-9]*", row["source_url"])
            and all(
                label and isinstance(number, int) and number > 0
                for label, number in row.get("related_docs", {}).items()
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
        ValueError: 回调标识、分组、来源、样例或回复类别不符合契约。
    """

    def read_rows(name: str) -> dict[str, dict]:
        """读取以回调标识为键的清单.

        Args:
            name: 清单名称。

        Returns:
            每个标识对应的唯一记录。

        Raises:
            ValueError: 标识重复或公开分支缺少有效的文档编号。
        """
        path = CONTRACTS.with_name(f"callback_{name}.jsonl")
        result = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            key = row["id"]
            if key in result:
                raise ValueError(f"Duplicate callback {key}")
            if name != "samples" and not row.get("compatibility_only"):
                if not row.get("sources") or not all(
                    isinstance(n, int) and n > 0 for n in row["sources"]
                ):
                    raise ValueError(f"Check callback sources: {key}")
            result[key] = row
        return result

    def links(record: dict) -> str:
        """列出该分支的企业微信文档.

        Args:
            record: 回调或被动回复契约。

        Returns:
            以官方页面编号为文本的链接。
        """
        return "、".join(f"[{n}]({DOC_ROOT}{n})" for n in record["sources"])

    inputs = read_rows("contracts")
    outputs = read_rows("replies")
    if inputs.keys() != read_rows("samples").keys() or {
        r["reply"] for r in inputs.values()
    } != {"none", *(r["reply"] for r in outputs.values())}:
        raise ValueError("Check callback contracts, samples and replies")
    documented = {k: v for k, v in inputs.items() if not v.get("compatibility_only")}
    roles = {**ROLES, "hardware": "型号"}
    groups = {"message": "普通回复", "none": "—", "card": "卡片更新"}
    sections: dict[str, list[dict]] = {prefix: [] for prefix in CALLBACK_SECTIONS}
    for key, row in documented.items():
        prefix = key.partition(".")[0]
        if prefix not in sections:
            raise ValueError(f"Unknown callback group: {prefix}")
        sections[prefix].append(row)
    navigation = [
        f"[{title}（{len(sections[prefix])}）](#{title})"
        for prefix, title in CALLBACK_SECTIONS.items()
    ]
    lines = [
        "",
        "## 接收回调",
        "",
        "### callback",
        "",
        f"支持 {len(documented)} 个接收分支和 {len(outputs)} 种被动回复。兼容拼写合并到同一模型，回调不计入 HTTP 接口总数。",
        "",
        " · ".join([*navigation, "[被动回复](#被动回复)"]),
        "",
        "从 `wecom_py.callback.models` 导入接收模型，使用 `@callback.on(模型类)` 注册处理函数。应用消息按 `MsgType`、事件按 `Event`、套件指令按 `InfoType` 区分，部分分支还要看 `ChangeType`。通过基础校验的未知事件或指令交给 `UnknownEvent`。",
        "",
        "应用和套件回调采用 XML。应用数据无回复时返回空正文，套件指令成功时返回 `success`。`SuiteTicket` 和 `ModelTicket` 由 SDK 写入 `ticket_store`，不能注册处理函数。",
        "",
        "硬件仅接收 JSON 型号票据。固定成功状态码和正文尚待核实，默认返回 HTTP 200 和空正文，可用 `model_ack` 指定正文。",
    ]
    for prefix, title in CALLBACK_SECTIONS.items():
        lines.extend(
            [
                "",
                f"#### {title}",
                "",
                "| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for row in sections[prefix]:
            labels = "、".join(roles[r] for r in row["roles"])
            lines.append(
                f"| `{row['id']}` | `{row['model']}` | {labels} | {groups[row['reply']]} | {links(row)} |"
            )
    lines.extend(
        [
            "",
            "#### 被动回复",
            "",
            "从 `wecom_py.callback.replies` 导入回复类。按接收分支允许的类别返回回复对象。“—”表示不支持被动回复，业务处理函数应返回 `None`。整卡更新使用 `UpdateTemplateCardReply(template_card=卡片对象)`，按钮更新仅限按钮交互、投票选择和多项选择型卡片。",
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
    groups = defaultdict(lambda: defaultdict(list))
    for row in records:
        # Stable route IDs can outlive the original Python module layout.
        module = row["resource"].removeprefix("api.").rsplit(".", 2)[0]
        groups[module.partition(".")[0]][module].append(row)
    modules = [name for section in SECTIONS.values() for name in section]
    if set(groups) != set(modules) or len(modules) != len(groups):
        raise ValueError(
            f"Check API navigation for modules: {set(groups) ^ set(modules)}"
        )
    resource_count = len({row["resource"].rsplit(".", 1)[0] for row in records})
    lines = [
        "# 企业微信接口索引",
        "",
        f"[安装与快速上手](README.md) · {len(groups)} 个一级模块 · {resource_count} 个资源类 · {len(records)} 个 HTTP 接口",
        "",
        "[按业务查找](#按业务查找) · [凭据与身份](#凭据与身份) · [接收回调](#callback) · [被动回复](#被动回复)",
        "",
        "按业务选择模块，或搜索中文名称、Python 方法名和请求路径。点击接口名称查看企业微信官方文档，点击方法路径查看参数和调用限制，点击返回类型查看对应模型的字段。纯字节响应 `bytes` 没有模型。",
        "",
        "方法路径省略了 `wecom_py.api.` 前缀。例如，从 `wecom_py.api.external_contact.product` 导入 `ProductAPI`，调用 `ProductAPI(client).get_product_album_list()` 即可获取商品图册列表。异步调用从 `wecom_py.aio_api.external_contact.product` 导入同名类，并在调用前加 `await`。",
        "",
        "## 按业务查找",
        "",
        "| 业务 | 模块 | 接口数 |",
        "| --- | --- | ---: |",
    ]
    for title, names in SECTIONS.items():
        links = "、".join(f"[{label}](#{name})" for name, label in names.items())
        total = sum(len(rows) for name in names for rows in groups[name].values())
        lines.append(f"| [{title}](#{title}) | {links} | {total} |")
    lines.extend(
        [
            "",
            "## 凭据与身份",
            "",
            "HTTP 请求使用 `https://qyapi.weixin.qq.com`。常规令牌由[客户端](README.md#选择调用身份)获取。“受限身份”列出凭据要求之外明确不支持的应用类型。“—”表示未列出额外限制，实际调用仍需满足凭据、企业授权及应用可见范围要求。",
            "",
            "| 凭据 | 客户端或调用参数 |",
            "| --- | --- |",
            "| 企业 | `Client`、`CustomizedClient`，或已绑定授权企业的 `ThirdPartyClient` |",
            "| 企业 secret | `Client` 使用自建应用密钥，`CustomizedClient` 使用永久授权码 |",
            "| 下游企业 | 通过上游应用的 `client.for_downstream(...)` 绑定目标企业和应用 |",
            "| 套件、套件 ticket | `ThirdPartyClient` |",
            "| 服务商、服务商 secret | `ProviderClient` |",
            "| 机器人、机器人签名 | `BotClient` |",
            "| 型号、型号 ticket、设备 | `HardwareClient`，使用设备凭据时另需绑定设备 |",
            "| Webhook key | 群机器人或智能表格地址中的 `key` |",
            "| response_code | 智能机器人收到消息时取得的 `response_code` |",
            "| 注册同步 | 注册状态返回的 `contact_sync.access_token`，调用时传入 `access_token` |",
        ]
    )
    for section, names in SECTIONS.items():
        lines.extend(["", f"## {section}"])
        for name in names:
            lines.extend(["", f"### {name}"])
            modules_in_group = sorted(groups[name])
            if len(modules_in_group) > 1:
                # GitHub removes dots when generating anchors for module names.
                links = " · ".join(
                    f"[{module.partition('.')[2]}（{len(groups[name][module])}）](#{module.replace('.', '')})"
                    for module in modules_in_group
                )
                lines.extend(["", links])
            for module in modules_in_group:
                if module != name:
                    lines.extend(["", f"#### {module}"])
                lines.extend(
                    [
                        "",
                        "| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |",
                        "| --- | --- | --- | --- | --- | --- |",
                    ]
                )
                for row in sorted(groups[name][module], key=lambda r: r["resource"]):
                    denied = "、".join(ROLES[key] for key in row["unsupported"]) or "—"
                    label = row["title"].replace("|", "／")
                    docs = [f"[{label}]({row['source_url']})"]
                    for topic, number in row.get("related_docs", {}).items():
                        docs.append(f"[{topic}]({DOC_ROOT}{number})")
                    method, response = source_links(row)
                    lines.append(
                        f"| {'、'.join(docs)} | {method} | {row['auth']} | {denied} | "
                        f"{response} | `{row['method']} {row['path']}` |"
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
