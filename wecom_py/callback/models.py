"""企业微信接收模型，由 tools/generate_callback_models.py 生成."""

from typing import Optional, Union

from pydantic import Field

from ._base import AppMessage as AppMessage
from ._base import (
    Approval,
    BatchJob,
    ComponentPermission,
    Node,
    Nonempty,
    OpenApproval,
    SchoolChange,
    TicketValue,
)
from ._base import Event as Event
from ._base import Incoming as Incoming
from ._base import Message as Message
from ._base import ModelTicket as ModelTicket
from ._base import SuiteEvent as SuiteEvent
from ._base import UnknownEvent as UnknownEvent


class LocationReportEvent(Event):
    """接收 event.LOCATION 回调.

    Attributes:
        latitude: 纬度，协议字段 Latitude。
        longitude: 经度，协议字段 Longitude。
        precision: 定位精度，协议字段 Precision。
        app_type: 应用类型，协议字段 AppType。
    """

    latitude: float = Field(alias="Latitude")
    longitude: float = Field(alias="Longitude")
    precision: float = Field(alias="Precision")
    app_type: Optional[str] = Field(None, alias="AppType")


class ActiveRestoredEvent(Event):
    """接收 event.active_restored 回调."""


class AddScheduleEvent(Event):
    """接收 event.add_schedule 回调.

    Attributes:
        cal_id: 日历标识，协议字段 CalId。
        schedule_id: 日程标识，协议字段 ScheduleId。
    """

    cal_id: Nonempty = Field(alias="CalId")
    schedule_id: Nonempty = Field(alias="ScheduleId")


class AppEmailChangeReceiveEmailEvent(Event):
    """接收 event.app_email_change.receive_email 回调.

    Attributes:
        amount: 数量，协议字段 Amount。
    """

    amount: Optional[int] = Field(None, alias="Amount")


class BatchJobResultEvent(Event):
    """接收 event.batch_job_result 回调.

    Attributes:
        batch_job: 异步任务结果，协议字段 BatchJob。
    """

    batch_job: BatchJob = Field(alias="BatchJob")


class BookMeetingRoomEvent(Event):
    """接收 event.book_meeting_room 回调.

    Attributes:
        meeting_room_id: 会议室标识，协议字段 MeetingRoomId。
        booking_id: 预订编号，协议字段 BookingId。
    """

    meeting_room_id: Optional[str] = Field(None, alias="MeetingRoomId")
    booking_id: Optional[str] = Field(None, alias="BookingId")


class CancelMeetingRoomEvent(Event):
    """接收 event.cancel_meeting_room 回调.

    Attributes:
        booking_id: 预订编号，协议字段 BookingId。
        meeting_room_id: 会议室标识，协议字段 MeetingRoomId。
    """

    booking_id: Optional[str] = Field(None, alias="BookingId")
    meeting_room_id: Optional[str] = Field(None, alias="MeetingRoomId")


class ChangeAppAdminEvent(Event):
    """接收 event.change_app_admin 回调."""


class ChangeChainCorpJoinEvent(Event):
    """接收 event.change_chain.corp_join 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
        corp_ids: 企业标识列表，协议字段 CorpIds。
    """

    chain_id: Nonempty = Field(alias="ChainId")
    corp_ids: Optional[Node] = Field(None, alias="CorpIds")


class ChangeChainCreateChainEvent(Event):
    """接收 event.change_chain.create_chain 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
    """

    chain_id: Nonempty = Field(alias="ChainId")


class ChangeChainCreateGroupEvent(Event):
    """接收 event.change_chain.create_group 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
        group_ids: 分组标识列表，协议字段 GroupIds。
    """

    chain_id: Nonempty = Field(alias="ChainId")
    group_ids: Optional[Node] = Field(None, alias="GroupIds")


class ChangeChainDeleteChainEvent(Event):
    """接收 event.change_chain.delete_chain 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
    """

    chain_id: Nonempty = Field(alias="ChainId")


class ChangeChainDeleteGroupEvent(Event):
    """接收 event.change_chain.delete_group 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
        group_ids: 分组标识列表，协议字段 GroupIds。
    """

    chain_id: Nonempty = Field(alias="ChainId")
    group_ids: Optional[Node] = Field(None, alias="GroupIds")


class ChangeChainRemoveCorpEvent(Event):
    """接收 event.change_chain.remove_corp 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
        corp_ids: 企业标识列表，协议字段 CorpIds。
    """

    chain_id: Nonempty = Field(alias="ChainId")
    corp_ids: Optional[Node] = Field(None, alias="CorpIds")


class ChangeChainUpdateChainEvent(Event):
    """接收 event.change_chain.update_chain 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
    """

    chain_id: Nonempty = Field(alias="ChainId")


class ChangeChainUpdateCorpEvent(Event):
    """接收 event.change_chain.update_corp 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
        corp_ids: 企业标识列表，协议字段 CorpIds。
    """

    chain_id: Nonempty = Field(alias="ChainId")
    corp_ids: Optional[Node] = Field(None, alias="CorpIds")


class ChangeChainUpdateGroupEvent(Event):
    """接收 event.change_chain.update_group 回调.

    Attributes:
        chain_id: 上下游标识，协议字段 ChainId。
        group_ids: 分组标识列表，协议字段 GroupIds。
    """

    chain_id: Nonempty = Field(alias="ChainId")
    group_ids: Optional[Node] = Field(None, alias="GroupIds")


class ChangeContactCreatePartyEvent(Event):
    """接收 event.change_contact.create_party 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        name: 名称，协议字段 Name。
        parent_id: 父部门标识，协议字段 ParentId。
        order: 部门排序值，协议字段 Order。
    """

    id_: Nonempty = Field(alias="Id")
    name: Optional[str] = Field(None, alias="Name")
    parent_id: Optional[str] = Field(None, alias="ParentId")
    order: Optional[str] = Field(None, alias="Order")


class ChangeContactCreateUserEvent(Event):
    """接收 event.change_contact.create_user 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        name: 名称，协议字段 Name。
        department: 所属部门，协议字段 Department。
        main_department: 主部门，协议字段 MainDepartment。
        is_leader_in_dept: 部门负责人标记，协议字段 IsLeaderInDept。
        direct_leader: 直属上级，协议字段 DirectLeader。
        position: 职务，协议字段 Position。
        mobile: 手机号，协议字段 Mobile。
        gender: 性别，协议字段 Gender。
        email: 邮箱，协议字段 Email。
        biz_mail: 企业邮箱，协议字段 BizMail。
        status: 业务状态，协议字段 Status。
        avatar: 头像地址，协议字段 Avatar。
        alias: 别名，协议字段 Alias。
        telephone: 座机号码，协议字段 Telephone。
        address: 地址，协议字段 Address。
        ext_attr: 扩展属性，协议字段 ExtAttr。
    """

    user_id: Nonempty = Field(alias="UserID")
    name: Optional[str] = Field(None, alias="Name")
    department: Optional[str] = Field(None, alias="Department")
    main_department: Optional[str] = Field(None, alias="MainDepartment")
    is_leader_in_dept: Optional[str] = Field(None, alias="IsLeaderInDept")
    direct_leader: Optional[str] = Field(None, alias="DirectLeader")
    position: Optional[str] = Field(None, alias="Position")
    mobile: Optional[str] = Field(None, alias="Mobile")
    gender: Optional[str] = Field(None, alias="Gender")
    email: Optional[str] = Field(None, alias="Email")
    biz_mail: Optional[str] = Field(None, alias="BizMail")
    status: Optional[str] = Field(None, alias="Status")
    avatar: Optional[str] = Field(None, alias="Avatar")
    alias: Optional[str] = Field(None, alias="Alias")
    telephone: Optional[str] = Field(None, alias="Telephone")
    address: Optional[str] = Field(None, alias="Address")
    ext_attr: Optional[Node] = Field(None, alias="ExtAttr")


class ChangeContactDeletePartyEvent(Event):
    """接收 event.change_contact.delete_party 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeContactDeleteUserEvent(Event):
    """接收 event.change_contact.delete_user 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
    """

    user_id: Nonempty = Field(alias="UserID")


class ChangeContactUpdatePartyEvent(Event):
    """接收 event.change_contact.update_party 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        name: 名称，协议字段 Name。
        parent_id: 父部门标识，协议字段 ParentId。
        order: 部门排序值，协议字段 Order。
    """

    id_: Nonempty = Field(alias="Id")
    name: Optional[str] = Field(None, alias="Name")
    parent_id: Optional[str] = Field(None, alias="ParentId")
    order: Optional[str] = Field(None, alias="Order")


class ChangeContactUpdateTagEvent(Event):
    """接收 event.change_contact.update_tag 回调.

    Attributes:
        tag_id: 标签标识，协议字段 TagId。
        add_user_items: 新增的成员，协议字段 AddUserItems。
        del_user_items: 移除的成员，协议字段 DelUserItems。
        add_party_items: 新增的部门，协议字段 AddPartyItems。
        del_party_items: 移除的部门，协议字段 DelPartyItems。
    """

    tag_id: Nonempty = Field(alias="TagId")
    add_user_items: Optional[str] = Field(None, alias="AddUserItems")
    del_user_items: Optional[str] = Field(None, alias="DelUserItems")
    add_party_items: Optional[str] = Field(None, alias="AddPartyItems")
    del_party_items: Optional[str] = Field(None, alias="DelPartyItems")


class ChangeContactUpdateUserEvent(Event):
    """接收 event.change_contact.update_user 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        new_user_id: 新成员标识，协议字段 NewUserID。
        name: 名称，协议字段 Name。
        department: 所属部门，协议字段 Department。
        main_department: 主部门，协议字段 MainDepartment。
        is_leader_in_dept: 部门负责人标记，协议字段 IsLeaderInDept。
        position: 职务，协议字段 Position。
        mobile: 手机号，协议字段 Mobile。
        gender: 性别，协议字段 Gender。
        email: 邮箱，协议字段 Email。
        status: 业务状态，协议字段 Status。
        avatar: 头像地址，协议字段 Avatar。
        alias: 别名，协议字段 Alias。
        telephone: 座机号码，协议字段 Telephone。
        address: 地址，协议字段 Address。
        ext_attr: 扩展属性，协议字段 ExtAttr。
        biz_mail: 企业邮箱，协议字段 BizMail。
        direct_leader: 直属上级，协议字段 DirectLeader。
    """

    user_id: Nonempty = Field(alias="UserID")
    new_user_id: Optional[str] = Field(None, alias="NewUserID")
    name: Optional[str] = Field(None, alias="Name")
    department: Optional[str] = Field(None, alias="Department")
    main_department: Optional[str] = Field(None, alias="MainDepartment")
    is_leader_in_dept: Optional[str] = Field(None, alias="IsLeaderInDept")
    position: Optional[str] = Field(None, alias="Position")
    mobile: Optional[str] = Field(None, alias="Mobile")
    gender: Optional[str] = Field(None, alias="Gender")
    email: Optional[str] = Field(None, alias="Email")
    status: Optional[str] = Field(None, alias="Status")
    avatar: Optional[str] = Field(None, alias="Avatar")
    alias: Optional[str] = Field(None, alias="Alias")
    telephone: Optional[str] = Field(None, alias="Telephone")
    address: Optional[str] = Field(None, alias="Address")
    ext_attr: Optional[Node] = Field(None, alias="ExtAttr")
    biz_mail: Optional[str] = Field(None, alias="BizMail")
    direct_leader: Optional[str] = Field(None, alias="DirectLeader")


class ChangeExternalChatCreateEvent(Event):
    """接收 event.change_external_chat.create 回调.

    Attributes:
        chat_id: 群聊标识，协议字段 ChatId。
    """

    chat_id: Nonempty = Field(alias="ChatId")


class ChangeExternalChatDismissEvent(Event):
    """接收 event.change_external_chat.dismiss 回调.

    Attributes:
        chat_id: 群聊标识，协议字段 ChatId。
    """

    chat_id: Nonempty = Field(alias="ChatId")


class ChangeExternalChatUpdateEvent(Event):
    """接收 event.change_external_chat.update 回调.

    Attributes:
        chat_id: 群聊标识，协议字段 ChatId。
        update_detail: 变更内容，协议字段 UpdateDetail。
        join_scene: 入群场景，协议字段 JoinScene。
        quit_scene: 退群场景，协议字段 QuitScene。
        mem_change_cnt: 变更成员数，协议字段 MemChangeCnt。
        mem_change_list: 成员变更明细，协议字段 MemChangeList。
        last_mem_ver: 上次成员版本，协议字段 LastMemVer。
        cur_mem_ver: 当前成员版本，协议字段 CurMemVer。
    """

    chat_id: Nonempty = Field(alias="ChatId")
    update_detail: Nonempty = Field(alias="UpdateDetail")
    join_scene: Optional[int] = Field(None, alias="JoinScene")
    quit_scene: Optional[int] = Field(None, alias="QuitScene")
    mem_change_cnt: Optional[int] = Field(None, alias="MemChangeCnt")
    mem_change_list: Optional[Node] = Field(None, alias="MemChangeList")
    last_mem_ver: Optional[str] = Field(None, alias="LastMemVer")
    cur_mem_ver: Optional[str] = Field(None, alias="CurMemVer")


class ChangeExternalContactAddExternalContactEvent(Event):
    """接收 event.change_external_contact.add_external_contact 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        state: 业务状态参数，协议字段 State。
        welcome_code: 欢迎语凭证，协议字段 WelcomeCode。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")
    state: Optional[str] = Field(None, alias="State")
    welcome_code: Optional[str] = Field(None, alias="WelcomeCode")


class ChangeExternalContactAddHalfExternalContactEvent(Event):
    """接收 event.change_external_contact.add_half_external_contact 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        state: 业务状态参数，协议字段 State。
        welcome_code: 欢迎语凭证，协议字段 WelcomeCode。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")
    state: Optional[str] = Field(None, alias="State")
    welcome_code: Optional[str] = Field(None, alias="WelcomeCode")


class ChangeExternalContactDelExternalContactEvent(Event):
    """接收 event.change_external_contact.del_external_contact 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        source: 来源，协议字段 Source。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")
    source: Optional[str] = Field(None, alias="Source")


class ChangeExternalContactDelFollowUserEvent(Event):
    """接收 event.change_external_contact.del_follow_user 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")


class ChangeExternalContactEditExternalContactEvent(Event):
    """接收 event.change_external_contact.edit_external_contact 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")


class ChangeExternalContactMsgAuditApprovedEvent(Event):
    """接收 event.change_external_contact.msg_audit_approved 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        welcome_code: 欢迎语凭证，协议字段 WelcomeCode。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")
    welcome_code: Optional[str] = Field(None, alias="WelcomeCode")


class ChangeExternalContactTransferFailEvent(Event):
    """接收 event.change_external_contact.transfer_fail 回调.

    Attributes:
        fail_reason: 失败原因，协议字段 FailReason。
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
    """

    fail_reason: Nonempty = Field(alias="FailReason")
    user_id: Optional[str] = Field(None, alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")


class ChangeExternalTagCreateEvent(Event):
    """接收 event.change_external_tag.create 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        tag_type: 标签类型，协议字段 TagType。
        strategy_id: 规则组标识，协议字段 StrategyId。
    """

    id_: Nonempty = Field(alias="Id")
    tag_type: Optional[str] = Field(None, alias="TagType")
    strategy_id: Optional[str] = Field(None, alias="StrategyId")


class ChangeExternalTagDeleteEvent(Event):
    """接收 event.change_external_tag.delete 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        tag_type: 标签类型，协议字段 TagType。
        strategy_id: 规则组标识，协议字段 StrategyId。
    """

    id_: Optional[str] = Field(None, alias="Id")
    tag_type: Optional[str] = Field(None, alias="TagType")
    strategy_id: Optional[str] = Field(None, alias="StrategyId")


class ChangeExternalTagShuffleEvent(Event):
    """接收 event.change_external_tag.shuffle 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        strategy_id: 规则组标识，协议字段 StrategyId。
    """

    id_: Optional[str] = Field(None, alias="Id")
    strategy_id: Optional[str] = Field(None, alias="StrategyId")


class ChangeExternalTagUpdateEvent(Event):
    """接收 event.change_external_tag.update 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        tag_type: 标签类型，协议字段 TagType。
        strategy_id: 规则组标识，协议字段 StrategyId。
    """

    id_: Nonempty = Field(alias="Id")
    tag_type: Optional[str] = Field(None, alias="TagType")
    strategy_id: Optional[str] = Field(None, alias="StrategyId")


class ChangeSchoolContactCreateDepartmentEvent(Event):
    """接收 event.change_school_contact.create_department 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeSchoolContactCreateParentEvent(Event):
    """接收 event.change_school_contact.create_parent 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeSchoolContactCreateStudentEvent(Event):
    """接收 event.change_school_contact.create_student 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeSchoolContactDeleteDepartmentEvent(Event):
    """接收 event.change_school_contact.delete_department 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeSchoolContactDeleteParentEvent(Event):
    """接收 event.change_school_contact.delete_parent 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeSchoolContactDeleteStudentEvent(Event):
    """接收 event.change_school_contact.delete_student 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeSchoolContactSubscribeEvent(Event):
    """接收 event.change_school_contact.subscribe 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeSchoolContactUnsubscribeEvent(Event):
    """接收 event.change_school_contact.unsubscribe 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class ChangeSchoolContactUpdateDepartmentEvent(Event):
    """接收 event.change_school_contact.update_department 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        new_id: 兼容扩展，变更后的标识（若返回），协议字段 NewId。
    """

    id_: Nonempty = Field(alias="Id")
    new_id: Optional[str] = Field(None, alias="NewId")


class ChangeSchoolContactUpdateParentEvent(Event):
    """接收 event.change_school_contact.update_parent 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        new_id: 兼容扩展，变更后的标识（若返回），协议字段 NewId。
    """

    id_: Nonempty = Field(alias="Id")
    new_id: Optional[str] = Field(None, alias="NewId")


class ChangeSchoolContactUpdateStudentEvent(Event):
    """接收 event.change_school_contact.update_student 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        new_id: 兼容扩展，变更后的标识（若返回），协议字段 NewId。
    """

    id_: Nonempty = Field(alias="Id")
    new_id: Optional[str] = Field(None, alias="NewId")


class ClickEvent(Event):
    """接收 event.click 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
    """

    event_key: str = Field(alias="EventKey")


class CloseInactiveAgentEvent(Event):
    """接收 event.close_inactive_agent 回调."""


class CustomerAcquisitionBalanceExhaustedEvent(Event):
    """接收 event.customer_acquisition.balance_exhausted 回调."""


class CustomerAcquisitionBalanceIncreasedEvent(Event):
    """接收 event.customer_acquisition.balance_increased 回调."""


class CustomerAcquisitionBalanceLowEvent(Event):
    """接收 event.customer_acquisition.balance_low 回调."""


class CustomerAcquisitionCustomerStartChatEvent(Event):
    """接收 event.customer_acquisition.customer_start_chat 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        link_id: 获客链接标识，协议字段 LinkId。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")
    link_id: Optional[str] = Field(None, alias="LinkId")


class CustomerAcquisitionDeleteLinkEvent(Event):
    """接收 event.customer_acquisition.delete_link 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")


class CustomerAcquisitionFriendRequestEvent(Event):
    """接收 event.customer_acquisition.friend_request 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
        state: 业务状态参数，协议字段 State。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")
    state: Optional[str] = Field(None, alias="State")


class CustomerAcquisitionLinkUnavailableEvent(Event):
    """接收 event.customer_acquisition.link_unavailable 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")


class CustomerAcquisitionMessageFromCustomerEvent(Event):
    """接收 event.customer_acquisition.message_from_customer 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        link_id: 获客链接标识，协议字段 LinkId。
        chat_seq: 消息序号，协议字段 ChatSeq。
        chat_key: 会话标识，协议字段 ChatKey。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    external_user_id: Optional[str] = Field(None, alias="ExternalUserID")
    link_id: Optional[str] = Field(None, alias="LinkId")
    chat_seq: Optional[str] = Field(None, alias="ChatSeq")
    chat_key: Optional[str] = Field(None, alias="ChatKey")


class CustomerAcquisitionOpenProfileEvent(Event):
    """接收 event.customer_acquisition.open_profile 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
        state: 业务状态参数，协议字段 State。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")
    state: Optional[str] = Field(None, alias="State")


class CustomerAcquisitionQuotaExpireSoonEvent(Event):
    """接收 event.customer_acquisition.quota_expire_soon 回调.

    Attributes:
        expire_time: 过期时间，Unix 秒，协议字段 ExpireTime。
        expire_quota_num: 即将过期的额度，协议字段 ExpireQuotaNum。
    """

    expire_time: Optional[int] = Field(None, alias="ExpireTime")
    expire_quota_num: Optional[int] = Field(None, alias="ExpireQuotaNum")


class DeleteCalendarEvent(Event):
    """接收 event.delete_calendar 回调.

    Attributes:
        cal_id: 日历标识，协议字段 CalId。
    """

    cal_id: Nonempty = Field(alias="CalId")


class DeleteScheduleEvent(Event):
    """接收 event.delete_schedule 回调.

    Attributes:
        cal_id: 日历标识，协议字段 CalId。
        schedule_id: 日程标识，协议字段 ScheduleId。
    """

    cal_id: Nonempty = Field(alias="CalId")
    schedule_id: Nonempty = Field(alias="ScheduleId")


class DeviceAccessControlDataReportEvent(Event):
    """接收 event.device_accesscontrol_data_report 回调.

    Attributes:
        create_time: 消息产生时间，Unix 秒，协议字段 TimeStamp。
        device_sn: 企业授权的硬件设备序列号，协议字段 DeviceSn。
        access_data_list: 门禁通行记录，Item 为逐条上报的数据，协议字段 AccessDataList。
    """

    create_time: int = Field(alias="TimeStamp", ge=0)
    device_sn: Nonempty = Field(alias="DeviceSn")
    access_data_list: Node = Field(alias="AccessDataList")


class DeviceCheckInDataReportEvent(Event):
    """接收 event.device_checkin_data_report 回调.

    Attributes:
        create_time: 消息产生时间，Unix 秒，协议字段 TimeStamp。
        device_sn: 企业授权的硬件设备序列号，协议字段 DeviceSn。
        checkin_data_list: 考勤记录，Item 为逐条上报的数据，协议字段 CheckinDataList。
    """

    create_time: int = Field(alias="TimeStamp", ge=0)
    device_sn: Nonempty = Field(alias="DeviceSn")
    checkin_data_list: Node = Field(alias="CheckinDataList")


class DeviceTemperatureDataReportEvent(Event):
    """接收 event.device_temperature_data_report 回调.

    Attributes:
        create_time: 消息产生时间，Unix 秒，协议字段 TimeStamp。
        device_sn: 企业授权的硬件设备序列号，协议字段 DeviceSn。
        temperature_data_list: 体温检测记录，Item 为逐条上报的数据，协议字段 TemperatureDataList。
    """

    create_time: int = Field(alias="TimeStamp", ge=0)
    device_sn: Nonempty = Field(alias="DeviceSn")
    temperature_data_list: Node = Field(alias="TemperatureDataList")


class DocChangeDeleteDocEvent(Event):
    """接收 event.doc_change.delete_doc 回调.

    Attributes:
        doc_id: 文档标识，协议字段 DocId。
    """

    doc_id: Union[Nonempty, list[Nonempty]] = Field(alias="DocId")


class DocChangeDeleteFormEvent(Event):
    """接收 event.doc_change.delete_form 回调.

    Attributes:
        form_id: 收集表标识，协议字段 FormId。
    """

    form_id: Union[Nonempty, list[Nonempty]] = Field(alias="FormId")


class DocChangeDocMemberChangeEvent(Event):
    """接收 event.doc_change.doc_member_change 回调.

    Attributes:
        doc_id: 文档标识，协议字段 DocId。
    """

    doc_id: Union[Nonempty, list[Nonempty]] = Field(alias="DocId")


class DocChangeFormCompleteEvent(Event):
    """接收 event.doc_change.form_complete 回调.

    Attributes:
        form_id: 收集表标识，协议字段 FormId。
    """

    form_id: Union[Nonempty, list[Nonempty]] = Field(alias="FormId")


class DocChangeFormSettingsChangeEvent(Event):
    """接收 event.doc_change.form_settings_change 回调.

    Attributes:
        form_id: 收集表标识，协议字段 FormId。
    """

    form_id: Union[Nonempty, list[Nonempty]] = Field(alias="FormId")


class EnterAgentEvent(Event):
    """接收 event.enter_agent 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
    """

    event_key: Optional[str] = Field(None, alias="EventKey")


class FinishVipAccountApprovalEvent(Event):
    """接收 event.finish_vip_account_approval 回调.

    Attributes:
        finish_type: 终止类型，协议字段 FinishType。
        apply_id: 申请单号，协议字段 ApplyId。
    """

    finish_type: Optional[str] = Field(None, alias="FinishType")
    apply_id: Nonempty = Field(alias="ApplyId")


class InactiveAlertEvent(Event):
    """接收 event.inactive_alert 回调.

    Attributes:
        effect_time: 生效时间，Unix 秒，协议字段 EffectTime。
    """

    effect_time: Optional[int] = Field(None, alias="EffectTime")


class KfAccountAuthChangeEvent(Event):
    """接收 event.kf_account_auth_change 回调.

    Attributes:
        auth_add_open_kf_id: 新增授权的客服帐号，协议字段 AuthAddOpenKfId。
        auth_del_open_kf_id: 撤销授权的客服帐号，协议字段 AuthDelOpenKfId。
    """

    auth_add_open_kf_id: Optional[Union[str, list[str]]] = Field(
        None, alias="AuthAddOpenKfId"
    )
    auth_del_open_kf_id: Optional[Union[str, list[str]]] = Field(
        None, alias="AuthDelOpenKfId"
    )


class KfMsgOrEvent(Event):
    """接收 event.kf_msg_or_event 回调.

    Attributes:
        token: 事件凭据，协议字段 Token。
        open_kf_id: 客服帐号标识，协议字段 OpenKfId。
    """

    token: Nonempty = Field(alias="Token")
    open_kf_id: Nonempty = Field(alias="OpenKfId")


class LivingStatusChangeEvent(Event):
    """接收 event.living_status_change 回调.

    Attributes:
        living_id: 直播标识，协议字段 LivingId。
        status: 业务状态，协议字段 Status。
    """

    living_id: Nonempty = Field(alias="LivingId")
    status: Optional[str] = Field(None, alias="Status")


class LocationSelectEvent(Event):
    """接收 event.location_select 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
        send_location_info: 选取的位置信息，协议字段 SendLocationInfo。
        app_type: 应用类型，协议字段 AppType。
    """

    event_key: str = Field(alias="EventKey")
    send_location_info: Node = Field(alias="SendLocationInfo")
    app_type: Optional[str] = Field(None, alias="AppType")


class LowActiveEvent(Event):
    """接收 event.low_active 回调."""


class LowActiveAlertEvent(Event):
    """接收 event.low_active_alert 回调.

    Attributes:
        effect_time: 生效时间，Unix 秒，协议字段 EffectTime。
    """

    effect_time: Optional[int] = Field(None, alias="EffectTime")


class MeetingChangeCancelEnrollEvent(Event):
    """接收 event.meeting_change.cancel_enroll 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
        enroll_id: 报名标识，协议字段 EnrollId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")
    enroll_id: Optional[str] = Field(None, alias="EnrollId")


class MeetingChangeCancelMeetingEvent(Event):
    """接收 event.meeting_change.cancel_meeting 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeCloseScreenShareEvent(Event):
    """接收 event.meeting_change.close_screen_share 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeDeleteRecordingEvent(Event):
    """接收 event.meeting_change.delete_recording 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeEnrollEvent(Event):
    """接收 event.meeting_change.enroll 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
        enroll_id: 报名标识，协议字段 EnrollId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")
    enroll_id: Optional[str] = Field(None, alias="EnrollId")


class MeetingChangeJoinFromMeetingRoomEvent(Event):
    """接收 event.meeting_change.join_from_meeting_room 回调.

    Attributes:
        operated_user: 被操作成员，协议字段 OperatedUser。
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    operated_user: Optional[Node] = Field(None, alias="OperatedUser")
    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeJoinMeetingEvent(Event):
    """接收 event.meeting_change.join_meeting 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeJoinMeetingBeforeHostEvent(Event):
    """接收 event.meeting_change.join_meeting_before_host 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeJoinWaitingRoomEvent(Event):
    """接收 event.meeting_change.join_waiting_room 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeMediumUploadEvent(Event):
    """接收 event.meeting_change.medium_upload 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
        all_upload_status: 全部素材的上传状态，协议字段 AllUploadStatus。
        upload_info: 上传明细，协议字段 UploadInfo。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")
    all_upload_status: Optional[str] = Field(None, alias="AllUploadStatus")
    upload_info: Optional[Union[Node, list[Node]]] = Field(None, alias="UploadInfo")


class MeetingChangeMeetingEndEvent(Event):
    """接收 event.meeting_change.meeting_end 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeMeetingMuteAllEvent(Event):
    """接收 event.meeting_change.meeting_mute_all 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeMeetingRoomResponseEvent(Event):
    """接收 event.meeting_change.meeting_room_response 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
        meeting_room_id: 会议室标识，协议字段 MeetingRoomId。
        mra_address: 会议室地址，协议字段 MraAddress。
        room_response_status: 会议室应答状态，协议字段 RoomResponseStatus。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")
    meeting_room_id: Optional[str] = Field(None, alias="MeetingRoomId")
    mra_address: Optional[Node] = Field(None, alias="MraAddress")
    room_response_status: int = Field(alias="RoomResponseStatus")


class MeetingChangeMeetingStartEvent(Event):
    """接收 event.meeting_change.meeting_start 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeMeetingUnmuteAllEvent(Event):
    """接收 event.meeting_change.meeting_unmute_all 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeModifyMeetingEvent(Event):
    """接收 event.meeting_change.modify_meeting 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeMoveToWaitingRoomEvent(Event):
    """接收 event.meeting_change.move_to_waiting_room 回调.

    Attributes:
        operated_user: 被操作成员，协议字段 OperatedUser。
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    operated_user: Optional[Node] = Field(None, alias="OperatedUser")
    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeOpenScreenShareEvent(Event):
    """接收 event.meeting_change.open_screen_share 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangePauseRecordingEvent(Event):
    """接收 event.meeting_change.pause_recording 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangePstnStatusUpdateEvent(Event):
    """接收 event.meeting_change.pstn_status_update 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
        pstn_status: 外呼状态，协议字段 PstnStatus。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")
    pstn_status: Optional[str] = Field(None, alias="PstnStatus")


class MeetingChangeQuitMeetingEvent(Event):
    """接收 event.meeting_change.quit_meeting 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeQuitWaitingRoomEvent(Event):
    """接收 event.meeting_change.quit_waiting_room 回调.

    Attributes:
        operated_user: 被操作成员，协议字段 OperatedUser。
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    operated_user: Optional[Node] = Field(None, alias="OperatedUser")
    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeRecordingCompleteEvent(Event):
    """接收 event.meeting_change.recording_complete 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeResumeRecordingEvent(Event):
    """接收 event.meeting_change.resume_recording 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeRoleChangeEvent(Event):
    """接收 event.meeting_change.role_change 回调.

    Attributes:
        operated_user: 被操作成员，协议字段 OperatedUser。
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    operated_user: Optional[Node] = Field(None, alias="OperatedUser")
    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeStartRecordingEvent(Event):
    """接收 event.meeting_change.start_recording 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeStopRecordingEvent(Event):
    """接收 event.meeting_change.stop_recording 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeWebinarRoleChangeEvent(Event):
    """接收 event.meeting_change.webinar_role_change 回调.

    Attributes:
        operated_user: 被操作成员，协议字段 OperatedUser。
        meeting_id: 会议标识，协议字段 MeetingId。
    """

    operated_user: Optional[Node] = Field(None, alias="OperatedUser")
    meeting_id: Nonempty = Field(alias="MeetingId")


class MeetingChangeWebinarWarmUpUploadEvent(Event):
    """接收 event.meeting_change.webinar_warm_up_upload 回调.

    Attributes:
        meeting_id: 会议标识，协议字段 MeetingId。
        warm_up_info: 暖场素材上传结果，协议字段 WarmUpInfo。
    """

    meeting_id: Nonempty = Field(alias="MeetingId")
    warm_up_info: Optional[Node] = Field(None, alias="WarmUpInfo")


class MeetingStatisticsStartMeetingEvent(Event):
    """接收 event.meeting_statistics.start_meeting 回调.

    Attributes:
        status: 业务状态，协议字段 Status。
    """

    status: Optional[str] = Field(None, alias="Status")


class ModifyCalendarEvent(Event):
    """接收 event.modify_calendar 回调.

    Attributes:
        cal_id: 日历标识，协议字段 CalId。
    """

    cal_id: Nonempty = Field(alias="CalId")


class ModifyScheduleEvent(Event):
    """接收 event.modify_schedule 回调.

    Attributes:
        cal_id: 日历标识，协议字段 CalId。
        schedule_id: 日程标识，协议字段 ScheduleId。
    """

    cal_id: Nonempty = Field(alias="CalId")
    schedule_id: Nonempty = Field(alias="ScheduleId")


class MsgauditNotifyEvent(Event):
    """接收 event.msgaudit_notify 回调."""


class OpenApprovalChangeEvent(Event):
    """接收 event.open_approval_change 回调.

    Attributes:
        approval_info: 审批信息，协议字段 ApprovalInfo。
    """

    approval_info: OpenApproval = Field(alias="ApprovalInfo")


class PicPhotoOrAlbumEvent(Event):
    """接收 event.pic_photo_or_album 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
        send_pics_info: 图片列表和数量，协议字段 SendPicsInfo。
    """

    event_key: str = Field(alias="EventKey")
    send_pics_info: Node = Field(alias="SendPicsInfo")


class PicSysphotoEvent(Event):
    """接收 event.pic_sysphoto 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
        send_pics_info: 图片列表和数量，协议字段 SendPicsInfo。
    """

    event_key: str = Field(alias="EventKey")
    send_pics_info: Node = Field(alias="SendPicsInfo")


class PicWeixinEvent(Event):
    """接收 event.pic_weixin 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
        send_pics_info: 图片列表和数量，协议字段 SendPicsInfo。
    """

    event_key: str = Field(alias="EventKey")
    send_pics_info: Node = Field(alias="SendPicsInfo")


class ProgramNotifyEvent(Event):
    """接收 event.program_notify 回调.

    Attributes:
        notify_id: 通知标识，协议字段 NotifyId。
        notify_scene: 通知场景，协议字段 NotifyScene。
    """

    notify_id: Nonempty = Field(alias="NotifyId")
    notify_scene: Optional[str] = Field(None, alias="NotifyScene")


class PublicEmailChangeReceiveEmailEvent(Event):
    """接收 event.public_email_change.receive_email 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        amount: 数量，协议字段 Amount。
    """

    id_: Nonempty = Field(alias="Id")
    amount: Optional[int] = Field(None, alias="Amount")


class ReopenInactiveAgentEvent(Event):
    """接收 event.reopen_inactive_agent 回调."""


class RespondScheduleEvent(Event):
    """接收 event.respond_schedule 回调.

    Attributes:
        cal_id: 日历标识，协议字段 CalId。
        schedule_id: 日程标识，协议字段 ScheduleId。
    """

    cal_id: Nonempty = Field(alias="CalId")
    schedule_id: Nonempty = Field(alias="ScheduleId")


class ScancodePushEvent(Event):
    """接收 event.scancode_push 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
        scan_code_info: 扫码结果，协议字段 ScanCodeInfo。
    """

    event_key: str = Field(alias="EventKey")
    scan_code_info: Node = Field(alias="ScanCodeInfo")


class ScancodeWaitmsgEvent(Event):
    """接收 event.scancode_waitmsg 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
        scan_code_info: 扫码结果，协议字段 ScanCodeInfo。
    """

    event_key: str = Field(alias="EventKey")
    scan_code_info: Node = Field(alias="ScanCodeInfo")


class SecurityChangeDomainIpEvent(Event):
    """接收 event.security.change_domain_ip 回调."""


class ShareAgentChangeEvent(Event):
    """接收 event.share_agent_change 回调."""


class ShareChainChangeEvent(Event):
    """接收 event.share_chain_change 回调."""


class SmartSheetChangeAddFiledEvent(Event):
    """接收 event.smart_sheet_change.add_filed 回调.

    Attributes:
        doc_id: 文档标识，协议字段 DocId。
        sheet_id: 工作表标识，协议字段 SheetId。
        field_id: 字段标识，协议字段 FieldId。
    """

    doc_id: Nonempty = Field(alias="DocId")
    sheet_id: Nonempty = Field(alias="SheetId")
    field_id: Union[Nonempty, list[Nonempty]] = Field(alias="FieldId")


class SmartSheetChangeAddRecordEvent(Event):
    """接收 event.smart_sheet_change.add_record 回调.

    Attributes:
        doc_id: 文档标识，协议字段 DocId。
        sheet_id: 工作表标识，协议字段 SheetId。
        record_id: 记录标识，协议字段 RecordId。
    """

    doc_id: Nonempty = Field(alias="DocId")
    sheet_id: Nonempty = Field(alias="SheetId")
    record_id: Union[Nonempty, list[Nonempty]] = Field(alias="RecordId")


class SmartSheetChangeDeleteFiledEvent(Event):
    """接收 event.smart_sheet_change.delete_filed 回调.

    Attributes:
        doc_id: 文档标识，协议字段 DocId。
        sheet_id: 工作表标识，协议字段 SheetId。
        field_id: 字段标识，协议字段 FieldId。
    """

    doc_id: Nonempty = Field(alias="DocId")
    sheet_id: Nonempty = Field(alias="SheetId")
    field_id: Union[Nonempty, list[Nonempty]] = Field(alias="FieldId")


class SmartSheetChangeDeleteRecordEvent(Event):
    """接收 event.smart_sheet_change.delete_record 回调.

    Attributes:
        doc_id: 文档标识，协议字段 DocId。
        sheet_id: 工作表标识，协议字段 SheetId。
        record_id: 记录标识，协议字段 RecordId。
    """

    doc_id: Nonempty = Field(alias="DocId")
    sheet_id: Nonempty = Field(alias="SheetId")
    record_id: Union[Nonempty, list[Nonempty]] = Field(alias="RecordId")


class SmartSheetChangeUpdateFiledEvent(Event):
    """接收 event.smart_sheet_change.update_filed 回调.

    Attributes:
        doc_id: 文档标识，协议字段 DocId。
        sheet_id: 工作表标识，协议字段 SheetId。
        field_id: 字段标识，协议字段 FieldId。
    """

    doc_id: Nonempty = Field(alias="DocId")
    sheet_id: Nonempty = Field(alias="SheetId")
    field_id: Union[Nonempty, list[Nonempty]] = Field(alias="FieldId")


class SmartSheetChangeUpdateRecordEvent(Event):
    """接收 event.smart_sheet_change.update_record 回调.

    Attributes:
        doc_id: 文档标识，协议字段 DocId。
        sheet_id: 工作表标识，协议字段 SheetId。
        record_id: 记录标识，协议字段 RecordId。
    """

    doc_id: Nonempty = Field(alias="DocId")
    sheet_id: Nonempty = Field(alias="SheetId")
    record_id: Union[Nonempty, list[Nonempty]] = Field(alias="RecordId")


class SubmitVipAccountApprovalEvent(Event):
    """接收 event.submit_vip_account_approval 回调.

    Attributes:
        apply_reason: 申请原因，协议字段 ApplyReason。
        business_type: 业务类别，协议字段 BusinessType。
        apply_id: 申请单号，协议字段 ApplyId。
    """

    apply_reason: Optional[str] = Field(None, alias="ApplyReason")
    business_type: Optional[str] = Field(None, alias="BusinessType")
    apply_id: Nonempty = Field(alias="ApplyId")


class SubscribeEvent(Event):
    """接收 event.subscribe 回调."""


class SwitchWorkbenchModeEvent(Event):
    """接收 event.switch_workbench_mode 回调.

    Attributes:
        mode: 工作台模式，协议字段 Mode。
    """

    mode: Nonempty = Field(alias="Mode")


class SysApprovalChangeEvent(Event):
    """接收 event.sys_approval_change 回调.

    Attributes:
        approval_info: 审批信息，协议字段 ApprovalInfo。
    """

    approval_info: Approval = Field(alias="ApprovalInfo")


class TemplateCardEvent(Event):
    """接收 event.template_card_event 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
        task_id: 任务标识，协议字段 TaskId。
        card_type: 卡片类型，协议字段 CardType。
        response_code: 响应码，协议字段 ResponseCode。
        selected_items: 卡片选项，协议字段 SelectedItems。
    """

    event_key: Optional[str] = Field(None, alias="EventKey")
    task_id: Nonempty = Field(alias="TaskId")
    card_type: Nonempty = Field(alias="CardType")
    response_code: Optional[str] = Field(None, alias="ResponseCode")
    selected_items: Optional[Node] = Field(None, alias="SelectedItems")


class TemplateCardMenuEvent(Event):
    """接收 event.template_card_menu_event 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
        task_id: 任务标识，协议字段 TaskId。
        card_type: 卡片类型，协议字段 CardType。
        response_code: 响应码，协议字段 ResponseCode。
    """

    event_key: Optional[str] = Field(None, alias="EventKey")
    task_id: Nonempty = Field(alias="TaskId")
    card_type: Nonempty = Field(alias="CardType")
    response_code: Optional[str] = Field(None, alias="ResponseCode")


class UnlicensedNotifyEvent(Event):
    """接收 event.unlicensed_notify 回调."""


class UnsubscribeEvent(Event):
    """接收 event.unsubscribe 回调."""


class UploadMediaJobFinishEvent(Event):
    """接收 event.upload_media_job_finish 回调.

    Attributes:
        job_id: 任务标识，协议字段 JobId。
    """

    job_id: Nonempty = Field(alias="JobId")


class ViewEvent(Event):
    """接收 event.view 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
    """

    event_key: str = Field(alias="EventKey")


class ViewMiniprogramEvent(Event):
    """接收 event.view_miniprogram 回调.

    Attributes:
        event_key: 事件键值，协议字段 EventKey。
    """

    event_key: str = Field(alias="EventKey")


class WedriveFileChangeCreateFileEvent(Event):
    """接收 event.wedrive_file_change.create_file 回调.

    Attributes:
        file_id: 文件标识，协议字段 FileId。
    """

    file_id: Union[Nonempty, list[Nonempty]] = Field(alias="FileId")


class WedriveFileChangeDeleteFileEvent(Event):
    """接收 event.wedrive_file_change.delete_file 回调.

    Attributes:
        file_id: 文件标识，协议字段 FileId。
    """

    file_id: Union[Nonempty, list[Nonempty]] = Field(alias="FileId")


class WedriveFileChangeMoveFileEvent(Event):
    """接收 event.wedrive_file_change.move_file 回调.

    Attributes:
        file_id: 文件标识，协议字段 FileId。
    """

    file_id: Union[Nonempty, list[Nonempty]] = Field(alias="FileId")


class WedriveFileChangeRenameFileEvent(Event):
    """接收 event.wedrive_file_change.rename_file 回调.

    Attributes:
        file_id: 文件标识，协议字段 FileId。
    """

    file_id: Union[Nonempty, list[Nonempty]] = Field(alias="FileId")


class WedriveFileChangeUpdateFileEvent(Event):
    """接收 event.wedrive_file_change.update_file 回调.

    Attributes:
        file_id: 文件标识，协议字段 FileId。
    """

    file_id: Union[Nonempty, list[Nonempty]] = Field(alias="FileId")


class WedriveInsufficientCapacityEvent(Event):
    """接收 event.wedrive_insufficient_capacity 回调."""


class WedriveSpaceChangeDismissSpaceEvent(Event):
    """接收 event.wedrive_space_change.dismiss_space 回调.

    Attributes:
        space_id: 空间标识，协议字段 SpaceId。
    """

    space_id: Union[Nonempty, list[Nonempty]] = Field(alias="SpaceId")


class WedriveSpaceChangeSpaceMemberChangeEvent(Event):
    """接收 event.wedrive_space_change.space_member_change 回调.

    Attributes:
        space_id: 空间标识，协议字段 SpaceId。
    """

    space_id: Union[Nonempty, list[Nonempty]] = Field(alias="SpaceId")


class WedriveSpaceChangeSpaceSecuritySettingsChangeEvent(Event):
    """接收 event.wedrive_space_change.space_security_settings_change 回调.

    Attributes:
        space_id: 空间标识，协议字段 SpaceId。
    """

    space_id: Union[Nonempty, list[Nonempty]] = Field(alias="SpaceId")


class ImageMessage(Message):
    """接收 message.image 回调.

    Attributes:
        pic_url: 图片地址，协议字段 PicUrl。
        media_id: 素材标识，协议字段 MediaId。
    """

    pic_url: Optional[str] = Field(None, alias="PicUrl")
    media_id: Nonempty = Field(alias="MediaId")


class LinkMessage(Message):
    """接收 message.link 回调.

    Attributes:
        title: 标题，协议字段 Title。
        description: 描述，协议字段 Description。
        url: 链接地址，协议字段 Url。
        pic_url: 图片地址，协议字段 PicUrl。
    """

    title: Nonempty = Field(alias="Title")
    description: Optional[str] = Field(None, alias="Description")
    url: Nonempty = Field(alias="Url")
    pic_url: Optional[str] = Field(None, alias="PicUrl")


class LocationMessage(Message):
    """接收 message.location 回调.

    Attributes:
        location_x: 纬度，协议字段 Location_X。
        location_y: 经度，协议字段 Location_Y。
        scale: 地图缩放级别，协议字段 Scale。
        label: 位置描述，协议字段 Label。
        app_type: 应用类型，协议字段 AppType。
    """

    location_x: float = Field(alias="Location_X")
    location_y: float = Field(alias="Location_Y")
    scale: int = Field(alias="Scale")
    label: Optional[str] = Field(None, alias="Label")
    app_type: Optional[str] = Field(None, alias="AppType")


class TextMessage(Message):
    """接收 message.text 回调.

    Attributes:
        content: 文本内容，协议字段 Content。
    """

    content: Nonempty = Field(alias="Content")


class VideoMessage(Message):
    """接收 message.video 回调.

    Attributes:
        media_id: 素材标识，协议字段 MediaId。
        thumb_media_id: 缩略图素材标识，协议字段 ThumbMediaId。
    """

    media_id: Nonempty = Field(alias="MediaId")
    thumb_media_id: Optional[str] = Field(None, alias="ThumbMediaId")


class VoiceMessage(Message):
    """接收 message.voice 回调.

    Attributes:
        media_id: 素材标识，协议字段 MediaId。
        format: 语音格式，协议字段 Format。
    """

    media_id: Nonempty = Field(alias="MediaId")
    format: Nonempty = Field(alias="Format")


class SuiteApproveSpecialAuthEvent(SuiteEvent):
    """接收 suite.approve_special_auth 回调.

    Attributes:
        auth_type: 授权类型，协议字段 AuthType。
    """

    auth_type: Optional[str] = Field(None, alias="AuthType")


class SuiteAuthDataPermissionEvent(SuiteEvent):
    """接收 suite.auth_data_permission 回调.

    Attributes:
        auth_type: 授权类型，协议字段 AuthType。
    """

    auth_type: Nonempty = Field(alias="AuthType")


class SuiteBatchJobResultEvent(SuiteEvent):
    """接收 suite.batch_job_result 回调.

    Attributes:
        timestamp: 消息产生时间，Unix 秒，协议字段 CreateTime。
        batch_job: 异步任务结果，协议字段 BatchJob。
    """

    timestamp: int = Field(alias="CreateTime", ge=0)
    batch_job: BatchJob = Field(alias="BatchJob")


class SuiteCancelAuthEvent(SuiteEvent):
    """接收 suite.cancel_auth 回调."""


class SuiteCancelDataPermissionEvent(SuiteEvent):
    """接收 suite.cancel_data_permission 回调.

    Attributes:
        auth_type: 授权类型，协议字段 AuthType。
    """

    auth_type: ComponentPermission = Field(alias="AuthType")


class SuiteCancelOrderEvent(SuiteEvent):
    """接收 suite.cancel_order 回调.

    Attributes:
        paid_corp_id: 付费企业标识，协议字段 PaidCorpId。
        order_id: 订单标识，协议字段 OrderId。
    """

    paid_corp_id: Nonempty = Field(alias="PaidCorpId")
    order_id: Nonempty = Field(alias="OrderId")


class SuiteCancelSpecialAuthEvent(SuiteEvent):
    """接收 suite.cancel_special_auth 回调.

    Attributes:
        auth_type: 授权类型，协议字段 AuthType。
    """

    auth_type: Optional[str] = Field(None, alias="AuthType")


class SuiteChangeAuthEvent(SuiteEvent):
    """接收 suite.change_auth 回调.

    Attributes:
        state: 业务状态参数，协议字段 State。
        extra_info: 附加信息，协议字段 ExtraInfo。
    """

    state: Optional[str] = Field(None, alias="State")
    extra_info: Optional[Union[str, Node]] = Field(None, alias="ExtraInfo")


class SuiteChangeContactCreatePartyEvent(SuiteEvent):
    """接收 suite.change_contact.create_party 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        name: 名称，协议字段 Name。
        parent_id: 父部门标识，协议字段 ParentId。
        order: 部门排序值，协议字段 Order。
    """

    id_: Nonempty = Field(alias="Id")
    name: Optional[str] = Field(None, alias="Name")
    parent_id: Optional[str] = Field(None, alias="ParentId")
    order: Optional[str] = Field(None, alias="Order")


class SuiteChangeContactCreateUserEvent(SuiteEvent):
    """接收 suite.change_contact.create_user 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        open_user_id: 开放成员标识，协议字段 OpenUserID。
        name: 名称，协议字段 Name。
        department: 所属部门，协议字段 Department。
        main_department: 主部门，协议字段 MainDepartment。
        is_leader_in_dept: 部门负责人标记，协议字段 IsLeaderInDept。
        direct_leader: 直属上级，协议字段 DirectLeader。
        mobile: 手机号，协议字段 Mobile。
        position: 职务，协议字段 Position。
        gender: 性别，协议字段 Gender。
        email: 邮箱，协议字段 Email。
        biz_mail: 企业邮箱，协议字段 BizMail。
        avatar: 头像地址，协议字段 Avatar。
        alias: 别名，协议字段 Alias。
        telephone: 座机号码，协议字段 Telephone。
        ext_attr: 扩展属性，协议字段 ExtAttr。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    open_user_id: Optional[str] = Field(None, alias="OpenUserID")
    name: Optional[str] = Field(None, alias="Name")
    department: Optional[str] = Field(None, alias="Department")
    main_department: Optional[str] = Field(None, alias="MainDepartment")
    is_leader_in_dept: Optional[str] = Field(None, alias="IsLeaderInDept")
    direct_leader: Optional[str] = Field(None, alias="DirectLeader")
    mobile: Optional[str] = Field(None, alias="Mobile")
    position: Optional[str] = Field(None, alias="Position")
    gender: Optional[str] = Field(None, alias="Gender")
    email: Optional[str] = Field(None, alias="Email")
    biz_mail: Optional[str] = Field(None, alias="BizMail")
    avatar: Optional[str] = Field(None, alias="Avatar")
    alias: Optional[str] = Field(None, alias="Alias")
    telephone: Optional[str] = Field(None, alias="Telephone")
    ext_attr: Optional[Node] = Field(None, alias="ExtAttr")


class SuiteChangeContactDeletePartyEvent(SuiteEvent):
    """接收 suite.change_contact.delete_party 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class SuiteChangeContactDeleteUserEvent(SuiteEvent):
    """接收 suite.change_contact.delete_user 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        open_user_id: 开放成员标识，协议字段 OpenUserID。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    open_user_id: Optional[str] = Field(None, alias="OpenUserID")


class SuiteChangeContactUpdatePartyEvent(SuiteEvent):
    """接收 suite.change_contact.update_party 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        name: 名称，协议字段 Name。
        parent_id: 父部门标识，协议字段 ParentId。
        order: 部门排序值，协议字段 Order。
    """

    id_: Nonempty = Field(alias="Id")
    name: Optional[str] = Field(None, alias="Name")
    parent_id: Optional[str] = Field(None, alias="ParentId")
    order: Optional[str] = Field(None, alias="Order")


class SuiteChangeContactUpdateTagEvent(SuiteEvent):
    """接收 suite.change_contact.update_tag 回调.

    Attributes:
        tag_id: 标签标识，协议字段 TagId。
        add_user_items: 新增的成员，协议字段 AddUserItems。
        del_user_items: 移除的成员，协议字段 DelUserItems。
        add_party_items: 新增的部门，协议字段 AddPartyItems。
        del_party_items: 移除的部门，协议字段 DelPartyItems。
    """

    tag_id: Nonempty = Field(alias="TagId")
    add_user_items: Optional[str] = Field(None, alias="AddUserItems")
    del_user_items: Optional[str] = Field(None, alias="DelUserItems")
    add_party_items: Optional[str] = Field(None, alias="AddPartyItems")
    del_party_items: Optional[str] = Field(None, alias="DelPartyItems")


class SuiteChangeContactUpdateUserEvent(SuiteEvent):
    """接收 suite.change_contact.update_user 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        open_user_id: 开放成员标识，协议字段 OpenUserID。
        new_user_id: 新成员标识，协议字段 NewUserID。
        name: 名称，协议字段 Name。
        department: 所属部门，协议字段 Department。
        main_department: 主部门，协议字段 MainDepartment。
        is_leader_in_dept: 部门负责人标记，协议字段 IsLeaderInDept。
        direct_leader: 直属上级，协议字段 DirectLeader。
        mobile: 手机号，协议字段 Mobile。
        position: 职务，协议字段 Position。
        gender: 性别，协议字段 Gender。
        email: 邮箱，协议字段 Email。
        biz_mail: 企业邮箱，协议字段 BizMail。
        status: 业务状态，协议字段 Status。
        avatar: 头像地址，协议字段 Avatar。
        alias: 别名，协议字段 Alias。
        telephone: 座机号码，协议字段 Telephone。
        ext_attr: 扩展属性，协议字段 ExtAttr。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    open_user_id: Optional[str] = Field(None, alias="OpenUserID")
    new_user_id: Optional[str] = Field(None, alias="NewUserID")
    name: Optional[str] = Field(None, alias="Name")
    department: Optional[str] = Field(None, alias="Department")
    main_department: Optional[str] = Field(None, alias="MainDepartment")
    is_leader_in_dept: Optional[str] = Field(None, alias="IsLeaderInDept")
    direct_leader: Optional[str] = Field(None, alias="DirectLeader")
    mobile: Optional[str] = Field(None, alias="Mobile")
    position: Optional[str] = Field(None, alias="Position")
    gender: Optional[str] = Field(None, alias="Gender")
    email: Optional[str] = Field(None, alias="Email")
    biz_mail: Optional[str] = Field(None, alias="BizMail")
    status: Optional[str] = Field(None, alias="Status")
    avatar: Optional[str] = Field(None, alias="Avatar")
    alias: Optional[str] = Field(None, alias="Alias")
    telephone: Optional[str] = Field(None, alias="Telephone")
    ext_attr: Optional[Node] = Field(None, alias="ExtAttr")


class SuiteChangeEditonEvent(SuiteEvent):
    """接收 suite.change_editon 回调.

    Attributes:
        paid_corp_id: 付费企业标识，协议字段 PaidCorpId。
    """

    paid_corp_id: Nonempty = Field(alias="PaidCorpId")


class SuiteChangeExternalChatCreateEvent(SuiteEvent):
    """接收 suite.change_external_chat.create 回调.

    Attributes:
        chat_id: 群聊标识，协议字段 ChatId。
    """

    chat_id: Nonempty = Field(alias="ChatId")


class SuiteChangeExternalChatDismissEvent(SuiteEvent):
    """接收 suite.change_external_chat.dismiss 回调.

    Attributes:
        chat_id: 群聊标识，协议字段 ChatId。
    """

    chat_id: Nonempty = Field(alias="ChatId")


class SuiteChangeExternalChatUpdateEvent(SuiteEvent):
    """接收 suite.change_external_chat.update 回调.

    Attributes:
        chat_id: 群聊标识，协议字段 ChatId。
        update_detail: 变更内容，协议字段 UpdateDetail。
        join_scene: 入群场景，协议字段 JoinScene。
        quit_scene: 退群场景，协议字段 QuitScene。
        mem_change_cnt: 变更成员数，协议字段 MemChangeCnt。
        mem_change_list: 成员变更明细，协议字段 MemChangeList。
        last_mem_ver: 上次成员版本，协议字段 LastMemVer。
        cur_mem_ver: 当前成员版本，协议字段 CurMemVer。
    """

    chat_id: Nonempty = Field(alias="ChatId")
    update_detail: Nonempty = Field(alias="UpdateDetail")
    join_scene: Optional[int] = Field(None, alias="JoinScene")
    quit_scene: Optional[int] = Field(None, alias="QuitScene")
    mem_change_cnt: Optional[int] = Field(None, alias="MemChangeCnt")
    mem_change_list: Optional[Node] = Field(None, alias="MemChangeList")
    last_mem_ver: Optional[str] = Field(None, alias="LastMemVer")
    cur_mem_ver: Optional[str] = Field(None, alias="CurMemVer")


class SuiteChangeExternalContactAddExternalContactEvent(SuiteEvent):
    """接收 suite.change_external_contact.add_external_contact 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        state: 业务状态参数，协议字段 State。
        welcome_code: 欢迎语凭证，协议字段 WelcomeCode。
        link_id: 获客链接标识，协议字段 LinkId。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    external_user_id: Optional[str] = Field(None, alias="ExternalUserID")
    state: Optional[str] = Field(None, alias="State")
    welcome_code: Optional[str] = Field(None, alias="WelcomeCode")
    link_id: Optional[str] = Field(None, alias="LinkId")


class SuiteChangeExternalContactAddHalfExternalContactEvent(SuiteEvent):
    """接收 suite.change_external_contact.add_half_external_contact 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        state: 业务状态参数，协议字段 State。
        welcome_code: 欢迎语凭证，协议字段 WelcomeCode。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")
    state: Optional[str] = Field(None, alias="State")
    welcome_code: Optional[str] = Field(None, alias="WelcomeCode")


class SuiteChangeExternalContactDelExternalContactEvent(SuiteEvent):
    """接收 suite.change_external_contact.del_external_contact 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        source: 来源，协议字段 Source。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")
    source: Optional[str] = Field(None, alias="Source")


class SuiteChangeExternalContactDelFollowUserEvent(SuiteEvent):
    """接收 suite.change_external_contact.del_follow_user 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")


class SuiteChangeExternalContactEditExternalContactEvent(SuiteEvent):
    """接收 suite.change_external_contact.edit_external_contact 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
    """

    user_id: Nonempty = Field(alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")


class SuiteChangeExternalContactTransferFailEvent(SuiteEvent):
    """接收 suite.change_external_contact.transfer_fail 回调.

    Attributes:
        fail_reason: 失败原因，协议字段 FailReason。
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
    """

    fail_reason: Optional[str] = Field(None, alias="FailReason")
    user_id: Optional[str] = Field(None, alias="UserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")


class SuiteChangeExternalTagCreateEvent(SuiteEvent):
    """接收 suite.change_external_tag.create 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        tag_type: 标签类型，协议字段 TagType。
    """

    id_: Nonempty = Field(alias="Id")
    tag_type: Optional[str] = Field(None, alias="TagType")


class SuiteChangeExternalTagDeleteEvent(SuiteEvent):
    """接收 suite.change_external_tag.delete 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        tag_type: 标签类型，协议字段 TagType。
    """

    id_: Nonempty = Field(alias="Id")
    tag_type: Optional[str] = Field(None, alias="TagType")


class SuiteChangeExternalTagShuffleEvent(SuiteEvent):
    """接收 suite.change_external_tag.shuffle 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Optional[str] = Field(None, alias="Id")


class SuiteChangeExternalTagUpdateEvent(SuiteEvent):
    """接收 suite.change_external_tag.update 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        tag_type: 标签类型，协议字段 TagType。
    """

    id_: Nonempty = Field(alias="Id")
    tag_type: Optional[str] = Field(None, alias="TagType")


class SuiteChangeOrderEvent(SuiteEvent):
    """接收 suite.change_order 回调.

    Attributes:
        paid_corp_id: 付费企业标识，协议字段 PaidCorpId。
        old_order_id: 原订单标识，协议字段 OldOrderId。
        new_order_id: 新订单标识，协议字段 NewOrderId。
    """

    paid_corp_id: Nonempty = Field(alias="PaidCorpId")
    old_order_id: Nonempty = Field(alias="OldOrderId")
    new_order_id: Nonempty = Field(alias="NewOrderId")


class SuiteChangeSchoolContactCreateDepartmentEvent(SuiteEvent):
    """接收 suite.change_school_contact.create_department 回调.

    Attributes:
        timestamp: 消息产生时间，Unix 秒，协议字段 CreateTime。
        id_: 业务记录标识，协议字段 Id。
    """

    timestamp: int = Field(alias="CreateTime", ge=0)
    id_: Nonempty = Field(alias="Id")


class SuiteChangeSchoolContactCreateParentEvent(SuiteEvent):
    """接收 suite.change_school_contact.create_parent 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class SuiteChangeSchoolContactCreateStudentEvent(SuiteEvent):
    """接收 suite.change_school_contact.create_student 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class SuiteChangeSchoolContactDeleteDepartmentEvent(SuiteEvent):
    """接收 suite.change_school_contact.delete_department 回调.

    Attributes:
        timestamp: 消息产生时间，Unix 秒，协议字段 CreateTime。
        id_: 业务记录标识，协议字段 Id。
    """

    timestamp: int = Field(alias="CreateTime", ge=0)
    id_: Nonempty = Field(alias="Id")


class SuiteChangeSchoolContactDeleteParentEvent(SuiteEvent):
    """接收 suite.change_school_contact.delete_parent 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class SuiteChangeSchoolContactDeleteStudentEvent(SuiteEvent):
    """接收 suite.change_school_contact.delete_student 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class SuiteChangeSchoolContactSubscribeEvent(SuiteEvent):
    """接收 suite.change_school_contact.subscribe 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class SuiteChangeSchoolContactUnsubscribeEvent(SuiteEvent):
    """接收 suite.change_school_contact.unsubscribe 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
    """

    id_: Nonempty = Field(alias="Id")


class SuiteChangeSchoolContactUpdateDepartmentEvent(SuiteEvent):
    """接收 suite.change_school_contact.update_department 回调.

    Attributes:
        timestamp: 消息产生时间，Unix 秒，协议字段 CreateTime。
        id_: 业务记录标识，协议字段 Id。
        new_id: 兼容扩展，变更后的标识（若返回），协议字段 NewId。
    """

    timestamp: int = Field(alias="CreateTime", ge=0)
    id_: Nonempty = Field(alias="Id")
    new_id: Optional[str] = Field(None, alias="NewId")


class SuiteChangeSchoolContactUpdateParentEvent(SuiteEvent):
    """接收 suite.change_school_contact.update_parent 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        new_id: 兼容扩展，变更后的标识（若返回），协议字段 NewId。
    """

    id_: Nonempty = Field(alias="Id")
    new_id: Optional[str] = Field(None, alias="NewId")


class SuiteChangeSchoolContactUpdateStudentEvent(SuiteEvent):
    """接收 suite.change_school_contact.update_student 回调.

    Attributes:
        id_: 业务记录标识，协议字段 Id。
        new_id: 兼容扩展，变更后的标识（若返回），协议字段 NewId。
    """

    id_: Nonempty = Field(alias="Id")
    new_id: Optional[str] = Field(None, alias="NewId")


class SuiteChangeSchoolContactBatchEvent(SuiteEvent):
    """接收 suite.change_school_contact_batch 回调.

    Attributes:
        change_list: 家校变更明细，协议字段 ChangeList。
    """

    change_list: Union[SchoolChange, list[SchoolChange]] = Field(alias="ChangeList")


class SuiteChatArchiveAuditApprovedSingleEvent(SuiteEvent):
    """接收 suite.chat_archive_audit_approved_single 回调.

    Attributes:
        open_user_id: 开放成员标识，协议字段 OpenUserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        chat_id: 群聊标识，协议字段 ChatId。
    """

    open_user_id: Optional[str] = Field(None, alias="OpenUserID")
    external_user_id: Nonempty = Field(alias="ExternalUserID")
    chat_id: Optional[str] = Field(None, alias="ChatId")


class SuiteChatArchiveExportFinishedEvent(SuiteEvent):
    """接收 suite.chat_archive_export_finished 回调.

    Attributes:
        job_id: 任务标识，协议字段 JobId。
    """

    job_id: Nonempty = Field(alias="JobId")


class SuiteConversationNewMessageEvent(SuiteEvent):
    """接收 suite.conversation_new_message 回调.

    Attributes:
        token: 事件凭据，协议字段 Token。
    """

    token: Nonempty = Field(alias="Token")


class SuiteCorpArchAuthEvent(SuiteEvent):
    """接收 suite.corp_arch_auth 回调."""


class SuiteCreateAuthEvent(SuiteEvent):
    """接收 suite.create_auth 回调.

    Attributes:
        auth_code: 临时授权码，协议字段 AuthCode。
        state: 业务状态参数，协议字段 State。
        extra_info: 附加信息，协议字段 ExtraInfo。
    """

    auth_code: Nonempty = Field(alias="AuthCode")
    state: Optional[str] = Field(None, alias="State")
    extra_info: Optional[Union[str, Node]] = Field(None, alias="ExtraInfo")


class SuiteCustomerAcquisitionBalanceExhaustedEvent(SuiteEvent):
    """接收 suite.customer_acquisition.balance_exhausted 回调."""


class SuiteCustomerAcquisitionBalanceIncreasedEvent(SuiteEvent):
    """接收 suite.customer_acquisition.balance_increased 回调."""


class SuiteCustomerAcquisitionBalanceLowEvent(SuiteEvent):
    """接收 suite.customer_acquisition.balance_low 回调."""


class SuiteCustomerAcquisitionChangePriceEvent(SuiteEvent):
    """接收 suite.customer_acquisition.change_price 回调.

    Attributes:
        price: 价格，协议字段 Price。
        effective_time: 生效时间，Unix 秒，协议字段 EffectiveTime。
    """

    price: Optional[str] = Field(None, alias="Price")
    effective_time: Optional[int] = Field(None, alias="EffectiveTime")


class SuiteCustomerAcquisitionCustomerStartChatEvent(SuiteEvent):
    """接收 suite.customer_acquisition.customer_start_chat 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        link_id: 获客链接标识，协议字段 LinkId。
        state: 业务状态参数，协议字段 State。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    external_user_id: Optional[str] = Field(None, alias="ExternalUserID")
    link_id: Optional[str] = Field(None, alias="LinkId")
    state: Optional[str] = Field(None, alias="State")


class SuiteCustomerAcquisitionDeleteLinkEvent(SuiteEvent):
    """接收 suite.customer_acquisition.delete_link 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")


class SuiteCustomerAcquisitionFriendRequestEvent(SuiteEvent):
    """接收 suite.customer_acquisition.friend_request 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
        state: 业务状态参数，协议字段 State。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")
    state: Optional[str] = Field(None, alias="State")


class SuiteCustomerAcquisitionLinkUnavailableEvent(SuiteEvent):
    """接收 suite.customer_acquisition.link_unavailable 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")


class SuiteCustomerAcquisitionMessageFromCustomerEvent(SuiteEvent):
    """接收 suite.customer_acquisition.message_from_customer 回调.

    Attributes:
        user_id: 成员标识，协议字段 UserID。
        external_user_id: 外部联系人标识，协议字段 ExternalUserID。
        link_id: 获客链接标识，协议字段 LinkId。
        state: 业务状态参数，协议字段 State。
        chat_seq: 消息序号，协议字段 ChatSeq。
        chat_key: 会话标识，协议字段 ChatKey。
    """

    user_id: Optional[str] = Field(None, alias="UserID")
    external_user_id: Optional[str] = Field(None, alias="ExternalUserID")
    link_id: Optional[str] = Field(None, alias="LinkId")
    state: Optional[str] = Field(None, alias="State")
    chat_seq: Optional[str] = Field(None, alias="ChatSeq")
    chat_key: Optional[str] = Field(None, alias="ChatKey")


class SuiteCustomerAcquisitionOpenProfileEvent(SuiteEvent):
    """接收 suite.customer_acquisition.open_profile 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
        state: 业务状态参数，协议字段 State。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")
    state: Optional[str] = Field(None, alias="State")


class SuiteCustomerAcquisitionQuotaExpireSoonEvent(SuiteEvent):
    """接收 suite.customer_acquisition.quota_expire_soon 回调.

    Attributes:
        expire_time: 过期时间，Unix 秒，协议字段 ExpireTime。
        expire_quota_num: 即将过期的额度，协议字段 ExpireQuotaNum。
    """

    expire_time: Optional[int] = Field(None, alias="ExpireTime")
    expire_quota_num: Optional[int] = Field(None, alias="ExpireQuotaNum")


class SuiteCustomerAcquisitionServiceBalanceConsumedEvent(SuiteEvent):
    """接收 suite.customer_acquisition.service_balance_consumed 回调.

    Attributes:
        link_id: 获客链接标识，协议字段 LinkId。
        state: 业务状态参数，协议字段 State。
        once_key: 一次性标识，协议字段 OnceKey。
    """

    link_id: Optional[str] = Field(None, alias="LinkId")
    state: Optional[str] = Field(None, alias="State")
    once_key: Optional[str] = Field(None, alias="OnceKey")


class SuiteCustomerAcquisitionServiceBalanceExhaustedEvent(SuiteEvent):
    """接收 suite.customer_acquisition.service_balance_exhausted 回调."""


class SuiteCustomerAcquisitionServiceBalanceLowEvent(SuiteEvent):
    """接收 suite.customer_acquisition.service_balance_low 回调."""


class SuiteCustomerAcquisitionPermitChangeEvent(SuiteEvent):
    """接收 suite.customer_acquisition_permit_change 回调."""


class SuiteDeviceDataAuthChangeEvent(SuiteEvent):
    """接收 suite.device_data_auth_change 回调.

    Attributes:
        agent_id: 企业应用标识，协议字段 AgentID。
    """

    agent_id: int = Field(alias="AgentID")


class SuiteExpireDataPermissionEvent(SuiteEvent):
    """接收 suite.expire_data_permission 回调.

    Attributes:
        auth_type: 授权类型，协议字段 AuthType。
    """

    auth_type: Nonempty = Field(alias="AuthType")


class SuiteExpireRemindDataPermissionEvent(SuiteEvent):
    """接收 suite.expire_remind_data_permission 回调.

    Attributes:
        auth_type: 授权类型，协议字段 AuthType。
    """

    auth_type: Nonempty = Field(alias="AuthType")


class SuiteHitKeywordEvent(SuiteEvent):
    """接收 suite.hit_keyword 回调.

    Attributes:
        token: 事件凭据，协议字段 Token。
    """

    token: Nonempty = Field(alias="Token")


class SuiteOpenOrderEvent(SuiteEvent):
    """接收 suite.open_order 回调.

    Attributes:
        paid_corp_id: 付费企业标识，协议字段 PaidCorpId。
        order_id: 订单标识，协议字段 OrderId。
        operator_id: 操作人标识，协议字段 OperatorId。
    """

    paid_corp_id: Nonempty = Field(alias="PaidCorpId")
    order_id: Nonempty = Field(alias="OrderId")
    operator_id: Optional[str] = Field(None, alias="OperatorId")


class SuitePayForAppSuccessEvent(SuiteEvent):
    """接收 suite.pay_for_app_success 回调.

    Attributes:
        paid_corp_id: 付费企业标识，协议字段 PaidCorpId。
        order_id: 订单标识，协议字段 OrderId。
    """

    paid_corp_id: Nonempty = Field(alias="PaidCorpId")
    order_id: Nonempty = Field(alias="OrderId")


class SuiteRefundEvent(SuiteEvent):
    """接收 suite.refund 回调.

    Attributes:
        paid_corp_id: 付费企业标识，协议字段 PaidCorpId。
        order_id: 订单标识，协议字段 OrderId。
    """

    paid_corp_id: Nonempty = Field(alias="PaidCorpId")
    order_id: Nonempty = Field(alias="OrderId")


class SuiteResetPermanentCodeEvent(SuiteEvent):
    """接收 suite.reset_permanent_code 回调.

    Attributes:
        auth_code: 临时授权码，协议字段 AuthCode。
    """

    auth_code: Nonempty = Field(alias="AuthCode")


class SuiteShareAgentChangeEvent(SuiteEvent):
    """接收 suite.share_agent_change 回调.

    Attributes:
        app_id: 应用标识，协议字段 AppId。
        corp_id: 企业标识，协议字段 CorpId。
        agent_id: 应用 ID，协议字段 AgentId。
    """

    app_id: Optional[str] = Field(None, alias="AppId")
    corp_id: Optional[str] = Field(None, alias="CorpId")
    agent_id: Optional[str] = Field(None, alias="AgentId")


class SuiteShareChainChangeEvent(SuiteEvent):
    """接收 suite.share_chain_change 回调.

    Attributes:
        app_id: 应用标识，协议字段 AppId。
        corp_id: 企业标识，协议字段 CorpId。
        agent_id: 应用 ID，协议字段 AgentId。
    """

    app_id: Optional[str] = Field(None, alias="AppId")
    corp_id: Optional[str] = Field(None, alias="CorpId")
    agent_id: Optional[str] = Field(None, alias="AgentId")


class SuiteTicket(SuiteEvent):
    """接收 suite.suite_ticket 回调.

    Attributes:
        suite_ticket: 套件票据，最多 512 字节，协议字段 SuiteTicket。
    """

    suite_ticket: TicketValue = Field(alias="SuiteTicket")


ChangeSchoolContactUpdateDeparmtmentEvent = ChangeSchoolContactUpdateDepartmentEvent
ChangeSchoolContactDeleteDeparmtmentEvent = ChangeSchoolContactDeleteDepartmentEvent
ChangeSchoolContactCreateDeparmtmentEvent = ChangeSchoolContactCreateDepartmentEvent
_ROUTES: dict[str, tuple[type[Incoming], tuple[str, ...], str, bool]] = {
    "event.LOCATION": (
        LocationReportEvent,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "event.active_restored": (
        ActiveRestoredEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.add_schedule": (
        AddScheduleEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.app_email_change.receive_email": (
        AppEmailChangeReceiveEmailEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.batch_job_result": (
        BatchJobResultEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.book_meeting_room": (BookMeetingRoomEvent, ("self-built",), "none", False),
    "event.cancel_meeting_room": (
        CancelMeetingRoomEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_app_admin": (ChangeAppAdminEvent, ("third-party",), "none", False),
    "event.change_chain.corp_join": (
        ChangeChainCorpJoinEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_chain.create_chain": (
        ChangeChainCreateChainEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_chain.create_group": (
        ChangeChainCreateGroupEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_chain.delete_chain": (
        ChangeChainDeleteChainEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_chain.delete_group": (
        ChangeChainDeleteGroupEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_chain.remove_corp": (
        ChangeChainRemoveCorpEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_chain.update_chain": (
        ChangeChainUpdateChainEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_chain.update_corp": (
        ChangeChainUpdateCorpEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_chain.update_group": (
        ChangeChainUpdateGroupEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_contact.create_party": (
        ChangeContactCreatePartyEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.change_contact.create_user": (
        ChangeContactCreateUserEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_contact.delete_party": (
        ChangeContactDeletePartyEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.change_contact.delete_user": (
        ChangeContactDeleteUserEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_contact.update_party": (
        ChangeContactUpdatePartyEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.change_contact.update_tag": (
        ChangeContactUpdateTagEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.change_contact.update_user": (
        ChangeContactUpdateUserEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_chat.create": (
        ChangeExternalChatCreateEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_chat.dismiss": (
        ChangeExternalChatDismissEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_chat.update": (
        ChangeExternalChatUpdateEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_contact.add_external_contact": (
        ChangeExternalContactAddExternalContactEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_contact.add_half_external_contact": (
        ChangeExternalContactAddHalfExternalContactEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_contact.del_external_contact": (
        ChangeExternalContactDelExternalContactEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_contact.del_follow_user": (
        ChangeExternalContactDelFollowUserEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_contact.edit_external_contact": (
        ChangeExternalContactEditExternalContactEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_contact.msg_audit_approved": (
        ChangeExternalContactMsgAuditApprovedEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.change_external_contact.transfer_fail": (
        ChangeExternalContactTransferFailEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_tag.create": (
        ChangeExternalTagCreateEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_tag.delete": (
        ChangeExternalTagDeleteEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_tag.shuffle": (
        ChangeExternalTagShuffleEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_external_tag.update": (
        ChangeExternalTagUpdateEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.create_department": (
        ChangeSchoolContactCreateDepartmentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.create_parent": (
        ChangeSchoolContactCreateParentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.create_student": (
        ChangeSchoolContactCreateStudentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.delete_department": (
        ChangeSchoolContactDeleteDepartmentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.delete_parent": (
        ChangeSchoolContactDeleteParentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.delete_student": (
        ChangeSchoolContactDeleteStudentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.subscribe": (
        ChangeSchoolContactSubscribeEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.unsubscribe": (
        ChangeSchoolContactUnsubscribeEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.update_department": (
        ChangeSchoolContactUpdateDepartmentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.update_parent": (
        ChangeSchoolContactUpdateParentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.change_school_contact.update_student": (
        ChangeSchoolContactUpdateStudentEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.click": (
        ClickEvent,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "event.close_inactive_agent": (
        CloseInactiveAgentEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.customer_acquisition.balance_exhausted": (
        CustomerAcquisitionBalanceExhaustedEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.balance_increased": (
        CustomerAcquisitionBalanceIncreasedEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.balance_low": (
        CustomerAcquisitionBalanceLowEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.customer_start_chat": (
        CustomerAcquisitionCustomerStartChatEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.delete_link": (
        CustomerAcquisitionDeleteLinkEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.friend_request": (
        CustomerAcquisitionFriendRequestEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.link_unavailable": (
        CustomerAcquisitionLinkUnavailableEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.message_from_customer": (
        CustomerAcquisitionMessageFromCustomerEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.open_profile": (
        CustomerAcquisitionOpenProfileEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.customer_acquisition.quota_expire_soon": (
        CustomerAcquisitionQuotaExpireSoonEvent,
        ("customized", "self-built"),
        "none",
        False,
    ),
    "event.delete_calendar": (
        DeleteCalendarEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.delete_schedule": (
        DeleteScheduleEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.device_accesscontrol_data_report": (
        DeviceAccessControlDataReportEvent,
        ("third-party",),
        "none",
        False,
    ),
    "event.device_checkin_data_report": (
        DeviceCheckInDataReportEvent,
        ("third-party",),
        "none",
        False,
    ),
    "event.device_temperature_data_report": (
        DeviceTemperatureDataReportEvent,
        ("third-party",),
        "none",
        False,
    ),
    "event.doc_change.delete_doc": (
        DocChangeDeleteDocEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.doc_change.delete_form": (
        DocChangeDeleteFormEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.doc_change.doc_member_change": (
        DocChangeDocMemberChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.doc_change.form_complete": (
        DocChangeFormCompleteEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.doc_change.form_settings_change": (
        DocChangeFormSettingsChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.enter_agent": (
        EnterAgentEvent,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "event.finish_vip_account_approval": (
        FinishVipAccountApprovalEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.inactive_alert": (
        InactiveAlertEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.kf_account_auth_change": (
        KfAccountAuthChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.kf_msg_or_event": (
        KfMsgOrEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.living_status_change": (
        LivingStatusChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.location_select": (
        LocationSelectEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.low_active": (
        LowActiveEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.low_active_alert": (
        LowActiveAlertEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.meeting_change.cancel_enroll": (
        MeetingChangeCancelEnrollEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.cancel_meeting": (
        MeetingChangeCancelMeetingEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.meeting_change.close_screen_share": (
        MeetingChangeCloseScreenShareEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.delete_recording": (
        MeetingChangeDeleteRecordingEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.enroll": (
        MeetingChangeEnrollEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.join_from_meeting_room": (
        MeetingChangeJoinFromMeetingRoomEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.join_meeting": (
        MeetingChangeJoinMeetingEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.join_meeting_before_host": (
        MeetingChangeJoinMeetingBeforeHostEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.join_waiting_room": (
        MeetingChangeJoinWaitingRoomEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.medium_upload": (
        MeetingChangeMediumUploadEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.meeting_end": (
        MeetingChangeMeetingEndEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.meeting_mute_all": (
        MeetingChangeMeetingMuteAllEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.meeting_room_response": (
        MeetingChangeMeetingRoomResponseEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.meeting_start": (
        MeetingChangeMeetingStartEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.meeting_unmute_all": (
        MeetingChangeMeetingUnmuteAllEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.modify_meeting": (
        MeetingChangeModifyMeetingEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.meeting_change.move_to_waiting_room": (
        MeetingChangeMoveToWaitingRoomEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.open_screen_share": (
        MeetingChangeOpenScreenShareEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.pause_recording": (
        MeetingChangePauseRecordingEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.pstn_status_update": (
        MeetingChangePstnStatusUpdateEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.quit_meeting": (
        MeetingChangeQuitMeetingEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.quit_waiting_room": (
        MeetingChangeQuitWaitingRoomEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.recording_complete": (
        MeetingChangeRecordingCompleteEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.resume_recording": (
        MeetingChangeResumeRecordingEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.role_change": (
        MeetingChangeRoleChangeEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.start_recording": (
        MeetingChangeStartRecordingEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.stop_recording": (
        MeetingChangeStopRecordingEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.webinar_role_change": (
        MeetingChangeWebinarRoleChangeEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_change.webinar_warm_up_upload": (
        MeetingChangeWebinarWarmUpUploadEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.meeting_statistics.start_meeting": (
        MeetingStatisticsStartMeetingEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.modify_calendar": (
        ModifyCalendarEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.modify_schedule": (
        ModifyScheduleEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.msgaudit_notify": (MsgauditNotifyEvent, ("self-built",), "none", False),
    "event.open_approval_change": (
        OpenApprovalChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.pic_photo_or_album": (
        PicPhotoOrAlbumEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.pic_sysphoto": (
        PicSysphotoEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.pic_weixin": (
        PicWeixinEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.program_notify": (
        ProgramNotifyEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.public_email_change.receive_email": (
        PublicEmailChangeReceiveEmailEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.reopen_inactive_agent": (
        ReopenInactiveAgentEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.respond_schedule": (
        RespondScheduleEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.scancode_push": (
        ScancodePushEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.scancode_waitmsg": (
        ScancodeWaitmsgEvent,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "event.security.change_domain_ip": (
        SecurityChangeDomainIpEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.share_agent_change": (
        ShareAgentChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.share_chain_change": (
        ShareChainChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.smart_sheet_change.add_filed": (
        SmartSheetChangeAddFiledEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.smart_sheet_change.add_record": (
        SmartSheetChangeAddRecordEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.smart_sheet_change.delete_filed": (
        SmartSheetChangeDeleteFiledEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.smart_sheet_change.delete_record": (
        SmartSheetChangeDeleteRecordEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.smart_sheet_change.update_filed": (
        SmartSheetChangeUpdateFiledEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.smart_sheet_change.update_record": (
        SmartSheetChangeUpdateRecordEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.submit_vip_account_approval": (
        SubmitVipAccountApprovalEvent,
        ("self-built",),
        "none",
        False,
    ),
    "event.subscribe": (
        SubscribeEvent,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "event.switch_workbench_mode": (
        SwitchWorkbenchModeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.sys_approval_change": (
        SysApprovalChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.template_card_event": (
        TemplateCardEvent,
        ("customized", "self-built", "third-party"),
        "card",
        False,
    ),
    "event.template_card_menu_event": (
        TemplateCardMenuEvent,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "event.unlicensed_notify": (
        UnlicensedNotifyEvent,
        ("customized", "third-party"),
        "none",
        False,
    ),
    "event.unsubscribe": (
        UnsubscribeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.upload_media_job_finish": (
        UploadMediaJobFinishEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.view": (
        ViewEvent,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "event.view_miniprogram": (
        ViewMiniprogramEvent,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "event.wedrive_file_change.create_file": (
        WedriveFileChangeCreateFileEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.wedrive_file_change.delete_file": (
        WedriveFileChangeDeleteFileEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.wedrive_file_change.move_file": (
        WedriveFileChangeMoveFileEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.wedrive_file_change.rename_file": (
        WedriveFileChangeRenameFileEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.wedrive_file_change.update_file": (
        WedriveFileChangeUpdateFileEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.wedrive_insufficient_capacity": (
        WedriveInsufficientCapacityEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.wedrive_space_change.dismiss_space": (
        WedriveSpaceChangeDismissSpaceEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.wedrive_space_change.space_member_change": (
        WedriveSpaceChangeSpaceMemberChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "event.wedrive_space_change.space_security_settings_change": (
        WedriveSpaceChangeSpaceSecuritySettingsChangeEvent,
        ("customized", "self-built", "third-party"),
        "none",
        False,
    ),
    "message.image": (
        ImageMessage,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "message.link": (
        LinkMessage,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "message.location": (
        LocationMessage,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "message.text": (
        TextMessage,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "message.video": (
        VideoMessage,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "message.voice": (
        VoiceMessage,
        ("customized", "self-built", "third-party"),
        "message",
        False,
    ),
    "suite.approve_special_auth": (
        SuiteApproveSpecialAuthEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.auth_data_permission": (
        SuiteAuthDataPermissionEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.batch_job_result": (
        SuiteBatchJobResultEvent,
        ("third-party",),
        "none",
        False,
    ),
    "suite.cancel_auth": (
        SuiteCancelAuthEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.cancel_data_permission": (
        SuiteCancelDataPermissionEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.cancel_order": (
        SuiteCancelOrderEvent,
        ("customized", "third-party"),
        "none",
        False,
    ),
    "suite.cancel_special_auth": (
        SuiteCancelSpecialAuthEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.change_auth": (
        SuiteChangeAuthEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.change_contact.create_party": (
        SuiteChangeContactCreatePartyEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_contact.create_user": (
        SuiteChangeContactCreateUserEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_contact.delete_party": (
        SuiteChangeContactDeletePartyEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_contact.delete_user": (
        SuiteChangeContactDeleteUserEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_contact.update_party": (
        SuiteChangeContactUpdatePartyEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_contact.update_tag": (
        SuiteChangeContactUpdateTagEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_contact.update_user": (
        SuiteChangeContactUpdateUserEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_editon": (SuiteChangeEditonEvent, ("third-party",), "none", False),
    "suite.change_external_chat.create": (
        SuiteChangeExternalChatCreateEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_chat.dismiss": (
        SuiteChangeExternalChatDismissEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_chat.update": (
        SuiteChangeExternalChatUpdateEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_contact.add_external_contact": (
        SuiteChangeExternalContactAddExternalContactEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_contact.add_half_external_contact": (
        SuiteChangeExternalContactAddHalfExternalContactEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_contact.del_external_contact": (
        SuiteChangeExternalContactDelExternalContactEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_contact.del_follow_user": (
        SuiteChangeExternalContactDelFollowUserEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_contact.edit_external_contact": (
        SuiteChangeExternalContactEditExternalContactEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_contact.transfer_fail": (
        SuiteChangeExternalContactTransferFailEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_tag.create": (
        SuiteChangeExternalTagCreateEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_tag.delete": (
        SuiteChangeExternalTagDeleteEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_tag.shuffle": (
        SuiteChangeExternalTagShuffleEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_external_tag.update": (
        SuiteChangeExternalTagUpdateEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_order": (
        SuiteChangeOrderEvent,
        ("customized", "third-party"),
        "none",
        False,
    ),
    "suite.change_school_contact.create_department": (
        SuiteChangeSchoolContactCreateDepartmentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.create_parent": (
        SuiteChangeSchoolContactCreateParentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.create_student": (
        SuiteChangeSchoolContactCreateStudentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.delete_department": (
        SuiteChangeSchoolContactDeleteDepartmentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.delete_parent": (
        SuiteChangeSchoolContactDeleteParentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.delete_student": (
        SuiteChangeSchoolContactDeleteStudentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.subscribe": (
        SuiteChangeSchoolContactSubscribeEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.unsubscribe": (
        SuiteChangeSchoolContactUnsubscribeEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.update_department": (
        SuiteChangeSchoolContactUpdateDepartmentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.update_parent": (
        SuiteChangeSchoolContactUpdateParentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact.update_student": (
        SuiteChangeSchoolContactUpdateStudentEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.change_school_contact_batch": (
        SuiteChangeSchoolContactBatchEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.chat_archive_audit_approved_single": (
        SuiteChatArchiveAuditApprovedSingleEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.chat_archive_export_finished": (
        SuiteChatArchiveExportFinishedEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.conversation_new_message": (
        SuiteConversationNewMessageEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.corp_arch_auth": (SuiteCorpArchAuthEvent, ("third-party",), "none", True),
    "suite.create_auth": (
        SuiteCreateAuthEvent,
        ("customized", "third-party"),
        "none",
        False,
    ),
    "suite.customer_acquisition.balance_exhausted": (
        SuiteCustomerAcquisitionBalanceExhaustedEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.balance_increased": (
        SuiteCustomerAcquisitionBalanceIncreasedEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.balance_low": (
        SuiteCustomerAcquisitionBalanceLowEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.change_price": (
        SuiteCustomerAcquisitionChangePriceEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.customer_start_chat": (
        SuiteCustomerAcquisitionCustomerStartChatEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.delete_link": (
        SuiteCustomerAcquisitionDeleteLinkEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.friend_request": (
        SuiteCustomerAcquisitionFriendRequestEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.link_unavailable": (
        SuiteCustomerAcquisitionLinkUnavailableEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.message_from_customer": (
        SuiteCustomerAcquisitionMessageFromCustomerEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.open_profile": (
        SuiteCustomerAcquisitionOpenProfileEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.quota_expire_soon": (
        SuiteCustomerAcquisitionQuotaExpireSoonEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.service_balance_consumed": (
        SuiteCustomerAcquisitionServiceBalanceConsumedEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.customer_acquisition.service_balance_exhausted": (
        SuiteCustomerAcquisitionServiceBalanceExhaustedEvent,
        ("third-party",),
        "none",
        False,
    ),
    "suite.customer_acquisition.service_balance_low": (
        SuiteCustomerAcquisitionServiceBalanceLowEvent,
        ("third-party",),
        "none",
        False,
    ),
    "suite.customer_acquisition_permit_change": (
        SuiteCustomerAcquisitionPermitChangeEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.device_data_auth_change": (
        SuiteDeviceDataAuthChangeEvent,
        ("third-party",),
        "none",
        True,
    ),
    "suite.expire_data_permission": (
        SuiteExpireDataPermissionEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.expire_remind_data_permission": (
        SuiteExpireRemindDataPermissionEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.hit_keyword": (
        SuiteHitKeywordEvent,
        ("customized", "third-party"),
        "none",
        True,
    ),
    "suite.open_order": (
        SuiteOpenOrderEvent,
        ("customized", "third-party"),
        "none",
        False,
    ),
    "suite.pay_for_app_success": (
        SuitePayForAppSuccessEvent,
        ("customized", "third-party"),
        "none",
        False,
    ),
    "suite.refund": (SuiteRefundEvent, ("customized", "third-party"), "none", False),
    "suite.reset_permanent_code": (
        SuiteResetPermanentCodeEvent,
        ("customized", "third-party"),
        "none",
        False,
    ),
    "suite.share_agent_change": (
        SuiteShareAgentChangeEvent,
        ("third-party",),
        "none",
        False,
    ),
    "suite.share_chain_change": (
        SuiteShareChainChangeEvent,
        ("third-party",),
        "none",
        False,
    ),
    "suite.suite_ticket": (SuiteTicket, ("customized", "third-party"), "none", False),
    "model.model_ticket": (ModelTicket, ("hardware",), "none", False),
}
_ALIASES: dict[str, str] = {
    "event.change_school_contact.create_deparmtment": "event.change_school_contact.create_department",
    "event.change_school_contact.delete_deparmtment": "event.change_school_contact.delete_department",
    "event.change_school_contact.update_deparmtment": "event.change_school_contact.update_department",
    "suite.customer_aqcuisition.open_profile": "suite.customer_acquisition.open_profile",
}
_FIELD_ALIASES: dict[str, dict[str, str]] = {
    "event.device_accesscontrol_data_report": {"CreateTime": "TimeStamp"},
    "event.device_checkin_data_report": {
        "CheckInDataList": "CheckinDataList",
        "CreateTime": "TimeStamp",
    },
    "event.device_temperature_data_report": {"CreateTime": "TimeStamp"},
    "suite.batch_job_result": {"TimeStamp": "CreateTime"},
    "suite.change_school_contact.create_department": {"TimeStamp": "CreateTime"},
    "suite.change_school_contact.delete_department": {"TimeStamp": "CreateTime"},
    "suite.change_school_contact.update_department": {"TimeStamp": "CreateTime"},
}
