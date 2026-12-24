"""从独立的回调契约生成可静态检查的消息模型和分发表."""

import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "tests/fixtures/callback_contracts.jsonl"
TARGET = ROOT / "wecom_py/callback/models.py"
BASES = {"suite": "SuiteEvent", "event": "Event", "message": "Message"}
FIELDS = {
    "AgentID": "企业应用标识",
    "DeviceSn": "企业授权的硬件设备序列号",
    "CheckinDataList": "考勤记录，Item 为逐条上报的数据",
    "AccessDataList": "门禁通行记录，Item 为逐条上报的数据",
    "TemperatureDataList": "体温检测记录，Item 为逐条上报的数据",
    "AddPartyItems": "新增的部门",
    "AddUserItems": "新增的成员",
    "Address": "地址",
    "AgentId": "应用 ID",
    "Alias": "别名",
    "AllUploadStatus": "全部素材的上传状态",
    "Amount": "数量",
    "AppId": "应用标识",
    "AppType": "应用类型",
    "ApplyId": "申请单号",
    "ApplyReason": "申请原因",
    "ApprovalInfo": "审批信息",
    "AuthAddOpenKfId": "新增授权的客服帐号",
    "AuthCode": "临时授权码",
    "AuthDelOpenKfId": "撤销授权的客服帐号",
    "AuthType": "授权类型",
    "Avatar": "头像地址",
    "BatchJob": "异步任务结果",
    "BizMail": "企业邮箱",
    "BookingId": "预订编号",
    "BusinessType": "业务类别",
    "CalId": "日历标识",
    "CardType": "卡片类型",
    "ChainId": "上下游标识",
    "ChangeList": "家校变更明细",
    "ChatId": "群聊标识",
    "ChatKey": "会话标识",
    "ChatSeq": "消息序号",
    "Content": "文本内容",
    "CorpId": "企业标识",
    "CorpIds": "企业标识列表",
    "CurMemVer": "当前成员版本",
    "DelPartyItems": "移除的部门",
    "DelUserItems": "移除的成员",
    "Department": "所属部门",
    "Description": "描述",
    "DirectLeader": "直属上级",
    "DocId": "文档标识",
    "EffectTime": "生效时间，Unix 秒",
    "EffectiveTime": "生效时间，Unix 秒",
    "Email": "邮箱",
    "EnrollId": "报名标识",
    "EventKey": "事件键值",
    "ExpireQuotaNum": "即将过期的额度",
    "ExpireTime": "过期时间，Unix 秒",
    "ExtAttr": "扩展属性",
    "ExternalUserID": "外部联系人标识",
    "ExtraInfo": "附加信息",
    "FailReason": "失败原因",
    "FieldId": "字段标识",
    "FileId": "文件标识",
    "FinishType": "终止类型",
    "FormId": "收集表标识",
    "Format": "语音格式",
    "Gender": "性别",
    "GroupIds": "分组标识列表",
    "Id": "业务记录标识",
    "IsLeaderInDept": "部门负责人标记",
    "JobId": "任务标识",
    "JoinScene": "入群场景",
    "Label": "位置描述",
    "LastMemVer": "上次成员版本",
    "Latitude": "纬度",
    "LinkId": "获客链接标识",
    "LivingId": "直播标识",
    "Location_X": "纬度",
    "Location_Y": "经度",
    "Longitude": "经度",
    "MainDepartment": "主部门",
    "MediaId": "素材标识",
    "MeetingId": "会议标识",
    "MeetingRoomId": "会议室标识",
    "MemChangeCnt": "变更成员数",
    "MemChangeList": "成员变更明细",
    "Mobile": "手机号",
    "Mode": "工作台模式",
    "MraAddress": "会议室地址",
    "Name": "名称",
    "NewId": "兼容扩展，变更后的标识（若返回）",
    "NewOrderId": "新订单标识",
    "NewUserID": "新成员标识",
    "NotifyId": "通知标识",
    "NotifyScene": "通知场景",
    "OldOrderId": "原订单标识",
    "OnceKey": "一次性标识",
    "OpenKfId": "客服帐号标识",
    "OpenUserID": "开放成员标识",
    "OperatedUser": "被操作成员",
    "OperatorId": "操作人标识",
    "Order": "部门排序值",
    "OrderId": "订单标识",
    "PaidCorpId": "付费企业标识",
    "ParentId": "父部门标识",
    "PicUrl": "图片地址",
    "Position": "职务",
    "Precision": "定位精度",
    "Price": "价格",
    "PstnStatus": "外呼状态",
    "QuitScene": "退群场景",
    "RecordId": "记录标识",
    "ResponseCode": "响应码",
    "RoomResponseStatus": "会议室应答状态",
    "Scale": "地图缩放级别",
    "ScanCodeInfo": "扫码结果",
    "ScheduleId": "日程标识",
    "SelectedItems": "卡片选项",
    "SendLocationInfo": "选取的位置信息",
    "SendPicsInfo": "图片列表和数量",
    "SheetId": "工作表标识",
    "Source": "来源",
    "SpaceId": "空间标识",
    "State": "业务状态参数",
    "Status": "业务状态",
    "StrategyId": "规则组标识",
    "SuiteTicket": "套件票据，最多 512 字节",
    "TagId": "标签标识",
    "TagType": "标签类型",
    "TaskId": "任务标识",
    "Telephone": "座机号码",
    "ThumbMediaId": "缩略图素材标识",
    "Title": "标题",
    "Token": "事件凭据",
    "UpdateDetail": "变更内容",
    "UploadInfo": "上传明细",
    "Url": "链接地址",
    "UserID": "成员标识",
    "WarmUpInfo": "暖场素材上传结果",
    "WelcomeCode": "欢迎语凭证",
}


def field_name(alias: str) -> str:
    """将协议拼写转换为公开的属性名称.

    Args:
        alias: 协议字段。

    Returns:
        Python 属性名。
    """
    value = re.sub("([a-z0-9])([A-Z])", r"\1_\2", alias).lower()
    return "id_" if value == "id" else value


def render() -> str:
    """生成所有接收类型和对应的权限清单.

    Returns:
        由项目锁定的 Ruff 格式化的 Python 源码。
    """
    lines = [
        '"""企业微信接收模型，由 tools/generate_callback_models.py 生成."""',
        "from typing import Optional, Union",
        "",
        "from pydantic import Field",
        "",
        "from ._base import AppMessage as AppMessage",
        "from ._base import (Approval, BatchJob, ComponentPermission, Node, Nonempty, OpenApproval, SchoolChange, TicketValue)",
        "from ._base import Event as Event",
        "from ._base import Incoming as Incoming",
        "from ._base import Message as Message",
        "from ._base import ModelTicket as ModelTicket",
        "from ._base import SuiteEvent as SuiteEvent",
        "from ._base import UnknownEvent as UnknownEvent",
    ]
    table = ["_ROUTES: dict[str, tuple[type[Incoming],tuple[str,...],str,bool]] = {"]
    aliases = {}
    field_aliases = {}
    seen = set()
    for line in SOURCE.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        key = row["id"]
        name = row["model"]
        if key in seen or name in seen or not name.isidentifier():
            raise ValueError(f"Invalid callback identity {key}")
        seen.update((name, key))
        for alias, old_model in row.get("aliases", {}).items():
            if alias in aliases or alias.split(".", 1)[0] != key.split(".", 1)[0]:
                raise ValueError(f"Invalid callback alias {alias}")
            aliases[alias] = key
            if old_model:
                if not old_model.isidentifier() or old_model in seen:
                    raise ValueError(f"Invalid model alias {old_model}")
                seen.add(old_model)
                table.insert(0, f"{old_model} = {name}")
        if "field_aliases" in row:
            field_aliases[key] = dict(row["field_aliases"])
        roles = tuple(row["roles"])
        table.append(
            f"{key!r}: ({name},{roles!r},{row['reply']!r},{row.get('auth_corp', False)}),"
        )
        if key == "model.model_ticket":
            continue
        base = BASES[key.partition(".")[0]]
        fields = row["fields"]
        lines.extend([f"class {name}({base}):", f'    """接收 {key} 回调.'])
        clock = row.get("timestamp_field")
        if fields or clock:
            lines.extend(["", "    Attributes:"])
            if clock:
                attr, fallback = (
                    ("timestamp", "TimeStamp")
                    if base == "SuiteEvent"
                    else ("create_time", "CreateTime")
                )
                lines.append(
                    f"        {attr}: 消息产生时间，Unix 秒，协议字段 {clock}。"
                )
                field_aliases.setdefault(key, {})[fallback] = clock
            for alias in fields:
                lines.append(
                    f"        {field_name(alias)}: {FIELDS[alias]}，协议字段 {alias}。"
                )
        lines.append('    """')
        if clock:
            lines.append(f'    {attr}: int = Field(alias="{clock}", ge=0)')
        for alias, typ in fields.items():
            optional = typ.endswith("?")
            typ = typ.rstrip("?")
            if not re.fullmatch(r"[a-zA-Z, \[\]]+", typ):
                raise ValueError(f"Invalid type {typ}")
            annotation = f"Optional[{typ}]" if optional else typ
            default = "None, " if optional else ""
            lines.append(
                f'    {field_name(alias)}: {annotation} = Field({default}alias="{alias}")'
            )
    if seen.intersection(aliases):
        raise ValueError("A callback alias shadows a registered route")
    source = "\n".join(
        [
            *lines,
            *table,
            "}",
            f"_ALIASES: dict[str,str] = {aliases!r}",
            f"_FIELD_ALIASES: dict[str,dict[str,str]] = {field_aliases!r}",
        ]
    )
    return subprocess.run(
        ["ruff", "format", "--stdin-filename", str(TARGET), "-"],
        input=source,
        text=True,
        capture_output=True,
        check=True,
        cwd=ROOT,
    ).stdout


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    result = render()
    if parser.parse_args().check:
        if not TARGET.exists() or TARGET.read_text(encoding="utf-8") != result:
            raise SystemExit("Regenerate callback models")
    else:
        TARGET.write_text(result, encoding="utf-8")
