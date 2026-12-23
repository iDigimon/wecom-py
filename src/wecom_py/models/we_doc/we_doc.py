"""企业微信 we_doc.we_doc 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class CreateDocBody(TypedDict, total=False):
    """新建文档的 JSON 业务字段.

    Attributes:
        space_id: 空间spaceid。若指定`spaceid`，则`fatherid`也要同时指定，协议字段 spaceid。
        father_id: 父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。
        doc_type: 文档类型, 3:文档 4:表格 10:智能表格 11:智能文档，必填。
        doc_name: 文档名字（注意：文件名最多填255个字符, 超过255个字符会被截断），必填。
        admin_users: 文档管理员userid。
    """

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    doc_type: Required[int]
    doc_name: Required[str]
    admin_users: list[str]


class CreateDocResponse(StatusResponse):
    """新建文档的返回字段.

    Attributes:
        url: 新建文档的访问链接。
        doc_id: 新建文档的docid，协议字段 docid。
    """

    url: Optional[str] = Field(None, description="新建文档的访问链接")
    doc_id: Optional[str] = Field(None, alias="docid", description="新建文档的docid")


class CreateFormBody(TypedDict, total=False):
    """创建收集表的 JSON 业务字段.

    Attributes:
        space_id: 空间spaceid，协议字段 spaceid。
        father_id: 父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。
        form_info: 收集表信息，必填。
    """

    space_id: Annotated[str, Field(alias="spaceid")]
    father_id: Annotated[str, Field(alias="fatherid")]
    form_info: Required[JSONObject]


class CreateFormResponse(StatusResponse):
    """创建收集表的返回字段.

    Attributes:
        form_id: 收集表id，协议字段 formid。
    """

    form_id: Optional[str] = Field(None, alias="formid", description="收集表id")


class DelDocBody(TypedDict, total=False):
    """删除文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档docid（docid、formid只能填其中一个），仅可删除应用自己创建的文档，协议字段 docid。
        form_id: 收集表id（docid、formid只能填其中一个），仅可删除应用自己创建的收集表，协议字段 formid。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]


class DocGetAuthBody(TypedDict, total=False):
    """获取文档权限信息的 JSON 业务字段.

    Attributes:
        doc_id: 文档id，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class DocGetAuthResponse(StatusResponse):
    """获取文档权限信息的返回字段.

    Attributes:
        access_rule: 文档的查看规则。
        secure_setting: 文档安全设置。
        doc_member_list: 文档通知范围及权限列表。
        co_auth_list: 文档查看权限特定部门列表，可以直接浏览文档。
    """

    access_rule: Optional[JSONObject] = Field(None, description="文档的查看规则")
    secure_setting: JSONValue = Field(None, description="secure_setting")
    doc_member_list: Optional[list[JSONObject]] = Field(
        None, description="文档通知范围及权限列表"
    )
    co_auth_list: JSONValue = Field(
        None, description="文档查看权限特定部门列表，可以直接浏览文档"
    )


class DocShareBody(TypedDict, total=False):
    """分享文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档id（docid、formid只能填其中一个），协议字段 docid。
        form_id: 收集表标识，协议字段 formid。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]


class DocShareResponse(StatusResponse):
    """分享文档的返回字段.

    Attributes:
        share_url: 文档分享链接。
    """

    share_url: Optional[str] = Field(None, description="文档分享链接")


class FileUploadBody(TypedDict, total=False):
    """上传文档文件的 JSON 业务字段.

    Attributes:
        doc_id: 文档id，通过创建后获得，协议字段 docid，必填。
        file_name: 文件名字（注意：文件名最多填255个字符, 英文算1个, 汉字算2个），必填。
        file_base64_content: Base64 编码的文件内容，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    file_name: Required[str]
    file_base64_content: Required[str]


class FileUploadFinishBody(TypedDict, total=False):
    """分块上传完成的 JSON 业务字段.

    Attributes:
        upload_key: 文件上传凭证。不命中秒传时返回，作为file_upload_part参数，必填。
    """

    upload_key: Required[str]


class FileUploadFinishResponse(StatusResponse):
    """分块上传完成的返回字段.

    Attributes:
        file_url: 文件url。
    """

    file_url: Optional[str] = Field(None, description="文件url")


class FileUploadInitBody(TypedDict, total=False):
    """分块上传初始化的 JSON 业务字段.

    Attributes:
        doc_id: 文档id，通过创建后获得，协议字段 docid，必填。
        file_name: 文件名字，必填。
        size: 文件大小。最大支持20G，必填。
        block_sha: 文件分块累积sha值，按分块顺序填入数组，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    file_name: Required[str]
    size: Required[int]
    block_sha: Required[list[str]]


class FileUploadInitResponse(StatusResponse):
    """分块上传初始化的返回字段.

    Attributes:
        hit_exist: 是否命中秒传。
        upload_key: 文件上传凭证。
        file_url: 文件file_url。
    """

    hit_exist: Optional[bool] = Field(None, description="是否命中秒传")
    upload_key: Optional[str] = Field(None, description="文件上传凭证")
    file_url: Optional[str] = Field(None, description="文件file_url")


class FileUploadPartBody(TypedDict, total=False):
    """分块上传文件的 JSON 业务字段.

    Attributes:
        upload_key: 文件上传凭证。不命中秒传时返回，作为file_upload_part参数，必填。
        index: 文件分块号。文件内容按2M分块，**从1开始**，必填。
        file_base64_content: 分块的文件内容base64。（注意：只需要填入文件内容的Base64，不需要添加任何如："data:application/x-javascript;base64" 的数据类型描述信息），必填。
    """

    upload_key: Required[str]
    index: Required[int]
    file_base64_content: Required[str]


class FileUploadResponse(StatusResponse):
    """上传文档文件的返回字段.

    Attributes:
        file_url: 新建文件的url。
    """

    file_url: Optional[str] = Field(None, description="新建文件的url")


class GetDocBaseInfoBody(TypedDict, total=False):
    """获取文档基础信息的 JSON 业务字段.

    Attributes:
        doc_id: 文档docid，协议字段 docid，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]


class GetDocBaseInfoResponse(StatusResponse):
    """获取文档基础信息的返回字段.

    Attributes:
        doc_base_info: 文档基础信息。
    """

    doc_base_info: JSONValue = Field(None, description="doc_base_info")


class GetFormAnswerBody(TypedDict, total=False):
    """读取收集表答案的 JSON 业务字段.

    Attributes:
        repeated_id: 操作的收集表周期id，必填。
        answer_ids: 需要拉取的答案列表，批次大小最大100，必填。
    """

    repeated_id: Required[str]
    answer_ids: Required[list[int]]


class GetFormAnswerResponse(StatusResponse):
    """读取收集表答案的返回字段.

    Attributes:
        answer: 答案。
    """

    answer: Optional[JSONObject] = Field(None, description="答案")


class GetFormInfoBody(TypedDict, total=False):
    """获取收集表信息的 JSON 业务字段.

    Attributes:
        form_id: 操作的收集表ID，协议字段 formid，必填。
    """

    form_id: Required[Annotated[str, Field(alias="formid")]]


class GetFormInfoResponse(StatusResponse):
    """获取收集表信息的返回字段.

    Attributes:
        form_info: 收集表信息。
    """

    form_info: Optional[JSONObject] = Field(None, description="收集表信息")


class GetFormStatisticBody(TypedDict, total=False):
    """收集表的统计信息查询的 JSON 业务字段.

    Attributes:
        repeated_id: 操作的收集表的repeated_id,来源于get_form_info的返回，必填。
        req_type: 请求类型 1:只获取统计结果 2:获取已提交列表 3:获取未提交列表，必填。
        start_time: 拉取已提交列表时必填，其余type不填。筛选开始时间，以当天的00:00:00开始筛选。
        end_time: 拉取已提交列表时必填，其余type不填。筛选结束时间，以当天的23:59:59结束筛选。
        limit: 分页拉取时批次大小，最大10000。
        cursor: 分页拉取的游标，首次不传。
    """

    repeated_id: Required[str]
    req_type: Required[int]
    start_time: int
    end_time: int
    limit: int
    cursor: int


class GetFormStatisticResponse(StatusResponse):
    """收集表的统计信息查询的返回字段.

    Attributes:
        fill_cnt: 已填写次数。
        fill_user_cnt: 已填写人数。
        unfill_user_cnt: 未填写人数。
        submit_users: 已填写成员列表。
        unfill_users: 未填写成员列表。
        has_more: 是否还有更多成员。
        cursor: 下一页查询使用的游标。
    """

    fill_cnt: Optional[int] = Field(None, description="已填写次数")
    fill_user_cnt: Optional[int] = Field(None, description="已填写人数")
    unfill_user_cnt: Optional[int] = Field(None, description="未填写人数")
    submit_users: Optional[list[JSONObject]] = Field(None, description="已填写成员列表")
    unfill_users: Optional[list[JSONObject]] = Field(None, description="未填写成员列表")
    has_more: Optional[bool] = Field(None, description="是否还有更多成员")
    cursor: Optional[int] = Field(None, description="下一页查询使用的游标")


class ImageUploadBody(TypedDict, total=False):
    """上传文档图片的 JSON 业务字段.

    Attributes:
        doc_id: 文档ID，通过创建后获得，协议字段 docid，必填。
        base64_content: base64之后的图片内容，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    base64_content: Required[str]


class ImageUploadResponse(StatusResponse):
    """上传文档图片的返回字段.

    Attributes:
        url: 图片的url。
        height: 图片的高。
        width: 图片的宽。
        size: 图片的大小。
    """

    url: Optional[str] = Field(None, description="图片的url")
    height: JSONValue = Field(None, description="图片的高")
    width: JSONValue = Field(None, description="图片的宽")
    size: JSONValue = Field(None, description="图片的大小")


class ModDocJoinRuleBody(TypedDict, total=False):
    """修改文档加入规则的 JSON 业务字段.

    Attributes:
        doc_id: 操作的docid，协议字段 docid，必填。
        enable_corp_internal: 是否允许企业内成员浏览文档, 有值则覆盖。
        corp_internal_auth: 企业内成员主动查看文档后获得的权限类型 1:只读 2:读写, 有值则覆盖。
        enable_corp_external: 是否允许企业外成员浏览文档, 有值则覆盖。
        corp_external_auth: 企业外成员主浏览文档后获得的权限类型 1:只读 2:读写, 有值则覆盖。
        corp_internal_approve_only_by_admin: 企业内成员加入文档是否必须由管理员审批，enable_corp_internal为false时，只能为true，有值则覆盖。设置为true之前，文档需要有至少一个管理员。
        corp_external_approve_only_by_admin: 是否仅允许管理员审批企业外部的加入申请。
        ban_share_external: 是否禁止文档分享到企业外, 有值则覆盖。
        update_co_auth_list: 是否更新文档查看权限的特定部门, true时更新特定部门列表。
        co_auth_list: 需要更新文档查看权限特定部门时, 覆盖之前部门, 特别的: 列表为空则清空。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    enable_corp_internal: bool
    corp_internal_auth: int
    enable_corp_external: bool
    corp_external_auth: int
    corp_internal_approve_only_by_admin: bool
    corp_external_approve_only_by_admin: bool
    ban_share_external: bool
    update_co_auth_list: bool
    co_auth_list: list[JSONObject]


class ModDocMemberBody(TypedDict, total=False):
    """修改文档成员与权限的 JSON 业务字段.

    Attributes:
        doc_id: 操作的文档id，协议字段 docid，必填。
        update_file_member_list: 更新文档成员的列表, 批次大小最大100。
        del_file_member_list: 删除的文档成员列表，批次大小最大一百。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    update_file_member_list: list[JSONObject]
    del_file_member_list: list[JSONObject]


class ModDocSaftySettingBody(TypedDict, total=False):
    """修改文档安全设置的 JSON 业务字段.

    Attributes:
        doc_id: 操作的文档id，协议字段 docid，必填。
        enable_read_only_copy: 是否允许只读成员复制、下载文档，有值则覆盖，协议字段 enable_readonly_copy。
        watermark: 水印设置。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    enable_read_only_copy: Annotated[bool, Field(alias="enable_readonly_copy")]
    watermark: JSONObject


class ModifyFormBody(TypedDict, total=False):
    """编辑收集表的 JSON 业务字段.

    Attributes:
        oper: 操作类型。1：全量修改问题；2：全量修改设置，必填。
        form_id: 收集表id，协议字段 formid，必填。
        form_info: 收集表配置。
    """

    oper: Required[int]
    form_id: Required[Annotated[str, Field(alias="formid")]]
    form_info: JSONObject


class RenameDocBody(TypedDict, total=False):
    """重命名文档的 JSON 业务字段.

    Attributes:
        doc_id: 文档docid（docid、formid只能填其中一个） ，仅可修改应用自己创建的文档，协议字段 docid。
        form_id: 收集表id（docid、formid只能填其中一个） ，仅可修改应用自己创建的收集表，协议字段 formid。
        new_name: 重命名后的文档名 （注意：文档名最多填255个字符, 英文算1个, 汉字算2个, 超过255个字符会被截断），必填。
    """

    doc_id: Annotated[str, Field(alias="docid")]
    form_id: Annotated[str, Field(alias="formid")]
    new_name: Required[str]
