"""文档图片与文件上传的数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import StatusResponse, UInt64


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
    size: Required[UInt64]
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
        index: 文件分块号。文件内容按2M分块，从1开始，必填。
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
    height: Optional[Union[StrictInt, str]] = Field(None, description="图片的高")
    width: Optional[Union[StrictInt, str]] = Field(None, description="图片的宽")
    size: Optional[Union[StrictInt, str]] = Field(None, description="图片的大小")
