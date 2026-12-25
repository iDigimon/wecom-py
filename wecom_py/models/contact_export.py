"""通讯录导出任务的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, StatusResponse


class DepartmentBody(TypedDict, total=False):
    """导出部门的 JSON 业务字段.

    Attributes:
        encoding_aes_key: 保护通讯录导出文件的密钥，协议字段 encoding_aeskey，必填。
        block_size: 每块数据的部门数，支持范围[10^4^,10^6^]，默认值为10^6^。
    """

    encoding_aes_key: Required[Annotated[str, Field(alias="encoding_aeskey")]]
    block_size: Annotated[int, Field(ge=10000, le=1000000)]


class DepartmentResponse(StatusResponse):
    """导出部门的返回字段.

    Attributes:
        job_id: 任务ID，可通过获取导出结果接口查询任务结果，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class GetResultResponse(StatusResponse):
    """获取导出结果的返回字段.

    Attributes:
        status: 任务状态:0-未处理，1-处理中，2-完成，3-异常失败。
        data_list: 数据文件列表。
    """

    status: Optional[StrictInt] = Field(
        None, description="任务状态:0-未处理，1-处理中，2-完成，3-异常失败"
    )
    data_list: Optional[list[JSONObject]] = Field(None, description="数据文件列表")


class SimpleUserBody(TypedDict, total=False):
    """导出成员的 JSON 业务字段.

    Attributes:
        encoding_aes_key: 保护通讯录导出文件的密钥，协议字段 encoding_aeskey，必填。
        block_size: 每块数据的人员数，支持范围[10^4^,10^6^]，默认值为10^6^。
    """

    encoding_aes_key: Required[Annotated[str, Field(alias="encoding_aeskey")]]
    block_size: Annotated[int, Field(ge=10000, le=1000000)]


class SimpleUserResponse(StatusResponse):
    """导出成员的返回字段.

    Attributes:
        job_id: 任务ID，可通过获取导出结果接口查询任务结果，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class TagUserBody(TypedDict, total=False):
    """导出标签成员的 JSON 业务字段.

    Attributes:
        tag_id: 需要导出的标签，协议字段 tagid，必填。
        encoding_aes_key: 保护通讯录导出文件的密钥，协议字段 encoding_aeskey，必填。
        block_size: 每块数据的人员数和部门数之和，支持范围[10^4^,10^6^]，默认值为10^6^。
    """

    tag_id: Required[Annotated[int, Field(alias="tagid")]]
    encoding_aes_key: Required[Annotated[str, Field(alias="encoding_aeskey")]]
    block_size: Annotated[int, Field(ge=10000, le=1000000)]


class TagUserResponse(StatusResponse):
    """导出标签成员的返回字段.

    Attributes:
        job_id: 任务ID，可通过获取导出结果接口查询任务结果，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )


class UserBody(TypedDict, total=False):
    """导出成员详情的 JSON 业务字段.

    Attributes:
        encoding_aes_key: 保护通讯录导出文件的密钥，协议字段 encoding_aeskey，必填。
        block_size: 每块数据的人员数，支持范围[10^4^,10^6^]，默认值为10^6^。
    """

    encoding_aes_key: Required[Annotated[str, Field(alias="encoding_aeskey")]]
    block_size: Annotated[int, Field(ge=10000, le=1000000)]


class UserResponse(StatusResponse):
    """导出成员详情的返回字段.

    Attributes:
        job_id: 任务ID，可通过获取导出结果接口查询任务结果，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="任务ID，可通过获取导出结果接口查询任务结果"
    )
