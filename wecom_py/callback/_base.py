"""回调接收模型、公共信封字段和复合字段."""

from typing import Any, Literal, Optional, Union

from pydantic import BaseModel, ConfigDict, Field, PrivateAttr
from typing_extensions import Annotated

from wecom_py.core.models import JSONValue, max_utf8_bytes

Nonempty = Annotated[str, Field(min_length=1)]
TicketValue = Annotated[Nonempty, max_utf8_bytes(512)]
Node = dict[str, JSONValue]
ComponentPermission = Literal["customer_acquisition_comp"]


class Payload(BaseModel):
    """保留协议扩展字段，避免通过模型表示输出消息内容.

    Attributes:
        model_config: 输入只认协议别名，输出默认保留协议字段。
    """

    # 模块按需导入，模型在导入时构建，避免多个线程在首次请求时并发重建校验器。
    model_config = ConfigDict(
        extra="allow",
        hide_input_in_errors=True,
        serialize_by_alias=True,
        allow_inf_nan=False,
    )

    def __repr_args__(self):
        """从字符串表示中移除身份、票据及个人资料.

        Returns:
            空字段序列。
        """
        return ()


class Incoming(Payload):
    """已经验证的回调正文.

    Attributes:
        raw: 未经转换的明文字节，可能含敏感信息，不应写入日志。
    """

    _raw: bytes = PrivateAttr(default=b"")

    def model_post_init(self, context: Any, /) -> None:
        """单独保存分发器提供的原始报文，不把它作为可反序列化的业务字段.

        Args:
            context: 分发器传入的明文字节，手动构建时可为空。
        """
        if isinstance(context, bytes):
            self._raw = context

    @property
    def raw(self) -> bytes:
        """取得原始正文，包括有序重复节点.

        Returns:
            SDK 收到的完整解密结果。
        """
        return self._raw


class UnknownEvent(Incoming):
    """通过身份验证但尚未建模的应用消息或指令，协议字段保留在 model_extra."""


class AppMessage(Incoming):
    """应用数据回调的公共字段.

    Attributes:
        to_user_name: 接收企业标识 ToUserName。
        from_user_name: 发送者 FromUserName，部分服务通知不提供。
        create_time: CreateTime，Unix 秒。
        msg_type: MsgType，区分消息与事件。
        agent_id: AgentID，应用标识。
        from_user_tmp_open_id: FromUserTmpOpenId，临时成员标识。
    """

    to_user_name: Nonempty = Field(alias="ToUserName")
    from_user_name: Optional[str] = Field(None, alias="FromUserName")
    create_time: int = Field(alias="CreateTime", ge=0)
    msg_type: Nonempty = Field(alias="MsgType")
    agent_id: Optional[int] = Field(None, alias="AgentID")
    from_user_tmp_open_id: Optional[str] = Field(None, alias="FromUserTmpOpenId")


class Message(AppMessage):
    """来自成员的普通应用消息.

    Attributes:
        msg_id: MsgId，按原始字符串保留，可用于业务去重。
    """

    msg_id: Nonempty = Field(alias="MsgId")


class Event(AppMessage):
    """应用事件.

    Attributes:
        event: Event，区分大小写的事件标识。
        change_type: ChangeType，变更子类型。
    """

    event: Nonempty = Field(alias="Event")
    change_type: Optional[Nonempty] = Field(None, alias="ChangeType")


class SuiteEvent(Incoming):
    """第三方套件和代开发模板的指令.

    Attributes:
        suite_id: SuiteId，套件或模板标识。
        info_type: InfoType，指令类型。
        timestamp: TimeStamp，事件产生时间，Unix 秒。
        change_type: ChangeType，变更子类型。
        auth_corp_id: AuthCorpId，授权企业标识。
    """

    suite_id: Nonempty = Field(alias="SuiteId")
    info_type: Nonempty = Field(alias="InfoType")
    timestamp: int = Field(alias="TimeStamp", ge=0)
    change_type: Optional[Nonempty] = Field(None, alias="ChangeType")
    auth_corp_id: Optional[Nonempty] = Field(None, alias="AuthCorpId")


class ModelBaseInfo(Payload):
    """型号票据的基础信息.

    Attributes:
        req_id: 请求标识。
        create_time: createtime，事件时间，Unix 秒。
        model_id: 设备型号。
        service_corp_id: service_corpid，硬件服务商企业标识。
    """

    req_id: Nonempty
    create_time: int = Field(alias="createtime", strict=True, ge=0)
    model_id: Nonempty
    service_corp_id: Nonempty = Field(alias="service_corpid")


class ModelTicketData(Payload):
    """型号票据事件数据.

    Attributes:
        event_type: 固定为 model_ticket。
        model_ticket: 型号票据，最多 512 字节。
    """

    event_type: Literal["model_ticket"]
    model_ticket: TicketValue


class ModelTicket(Incoming):
    """智能硬件型号票据推送.

    Attributes:
        msg_type: 固定为 event。
        base_info: 型号及推送时间。
        event: 型号票据数据。
    """

    msg_type: Literal["event"]
    base_info: ModelBaseInfo
    event: ModelTicketData


class BatchJob(Payload):
    """异步处理结果.

    Attributes:
        job_id: JobId，任务编号。
        job_type: JobType，任务类型。
        err_code: ErrCode，错误码。
        err_msg: ErrMsg，错误说明。
    """

    job_id: Nonempty = Field(alias="JobId")
    job_type: str = Field(alias="JobType")
    err_code: Optional[int] = Field(None, alias="ErrCode")
    err_msg: Optional[str] = Field(None, alias="ErrMsg")


class Approval(Payload):
    """审批申请的当前状态.

    Attributes:
        sp_no: SpNo，审批编号。
        sp_no_str: SpNoStr，字符串编号。
        sp_name: SpName，模板名称。
        sp_status: SpStatus，审批状态码。
        template_id: TemplateId，模板标识。
        apply_time: ApplyTime，提交时间，Unix 秒。
        applyer: Applyer，申请人资料。
        sp_record: SpRecord，审批记录。
        process_list: ProcessList，审批流程。
        comments: Comments，批注。
    """

    sp_no: Optional[str] = Field(None, alias="SpNo")
    sp_no_str: Optional[str] = Field(None, alias="SpNoStr")
    sp_name: Optional[str] = Field(None, alias="SpName")
    sp_status: int = Field(alias="SpStatus")
    template_id: Optional[str] = Field(None, alias="TemplateId")
    apply_time: Optional[int] = Field(None, alias="ApplyTime")
    applyer: Optional[Node] = Field(None, alias="Applyer")
    sp_record: Optional[Union[Node, list[Node]]] = Field(None, alias="SpRecord")
    process_list: Optional[Node] = Field(None, alias="ProcessList")
    comments: Optional[Union[Node, list[Node]]] = Field(None, alias="Comments")


class OpenApproval(Payload):
    """应用审批流程变更.

    Attributes:
        third_no: ThirdNo，第三方单号。
        open_sp_status: OpenSpStatus，审批状态。
        open_template_id: OpenTemplateId，模板标识。
        approval_nodes: ApprovalNodes，审批节点。
        notify_nodes: NotifyNodes，抄送节点。
    """

    third_no: Nonempty = Field(alias="ThirdNo")
    open_sp_status: int = Field(alias="OpenSpStatus")
    open_template_id: Optional[str] = Field(None, alias="OpenTemplateId")
    approval_nodes: Optional[Node] = Field(None, alias="ApprovalNodes")
    notify_nodes: Optional[Union[str, Node]] = Field(None, alias="NotifyNodes")


class SchoolChange(Payload):
    """家校通讯录批量变更条目.

    Attributes:
        timestamp: TimeStamp，事件时间，Unix 秒。
        change_type: ChangeType，变更类型。
        id_: Id，成员或部门标识。
        new_id: NewId，变更后的成员标识。
    """

    timestamp: int = Field(alias="TimeStamp")
    change_type: Nonempty = Field(alias="ChangeType")
    id_: Nonempty = Field(alias="Id")
    new_id: Optional[str] = Field(None, alias="NewId")
