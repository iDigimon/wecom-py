"""WeCom's single-file multipart envelope includes a filelength disposition parameter."""

import mimetypes
import secrets
from pathlib import Path
from typing import Union

from .core.request import BinaryStream

Upload = Union[
    bytes,
    BinaryStream,
    tuple[str, Union[bytes, BinaryStream]],
    tuple[str, Union[bytes, BinaryStream], str],
]


def payment_image(media: Upload) -> Upload:
    """Give unnamed payment images the filename extension required by WeCom.

    Args:
        media: 文件字节、二进制流或带文件名的元组。

    Returns:
        带受支持的图片扩展名和文件内容的上传参数。
    """
    if isinstance(media, tuple):
        filename, source, *_ = media
    else:
        source = media
        filename = Path(str(getattr(source, "name", "upload"))).name
    suffix = Path(filename).suffix.lower()
    if suffix in (".jpg", ".jpeg", ".png", ".bmp"):
        return media
    if suffix:
        raise ValueError(
            "WeCom payment images require a JPG, JPEG, PNG or BMP filename"
        )

    if isinstance(source, bytes):
        header = source[:8]
    elif hasattr(source, "seekable") and source.seekable():
        position = source.tell()
        source.seek(0)
        try:
            header = source.read(8)
        finally:
            source.seek(position)
    else:
        source = source.read()
        header = source[:8]
    for magic, extension, mime in (
        (b"\xff\xd8\xff", ".jpg", "image/jpeg"),
        (b"\x89PNG\r\n\x1a\n", ".png", "image/png"),
        (b"BM", ".bmp", "image/bmp"),
    ):
        if header.startswith(magic):
            return (filename + extension, source, mime)
    raise ValueError("Expected JPEG, PNG or BMP data for the WeCom payment image")


def multipart_media(media: Upload):
    """构造包含文件长度的 multipart 请求.

    Args:
        media: 文件字节、二进制流或带文件名的元组。

    Returns:
        包含请求头和分块正文的传输选项。
    """
    mime = None
    if isinstance(media, tuple):
        filename, source, *content_types = media
        if content_types:
            mime = content_types[0]
    else:
        source = media
        filename = Path(str(getattr(source, "name", "upload"))).name
    if (
        not filename
        or any(c in filename for c in "\r\n\\:")
        or filename.startswith("/")
    ):
        raise ValueError("Invalid WeCom media filename")
    filename = filename.replace('"', "%22")
    mime = mime or mimetypes.guess_type(filename)[0] or "application/octet-stream"
    if "\r" in mime or "\n" in mime:
        raise ValueError("Invalid media content type")
    if isinstance(source, bytes):
        size = len(source)
    elif hasattr(source, "seekable") and source.seekable():
        size = source.seek(0, 2)
        source.seek(0)
    else:
        source = source.read()
        size = len(source)

    boundary = secrets.token_hex(16)
    prefix = (
        f'--{boundary}\r\nContent-Disposition: form-data; name="media"; filename="{filename}"; filelength={size}\r\n'
        f"Content-Type: {mime}\r\n\r\n"
    ).encode()
    suffix = f"\r\n--{boundary}--\r\n".encode()

    def chunks():
        """依次生成头部、文件块和尾部.

        Yields:
            下一段请求字节。
        """
        yield prefix
        if isinstance(source, bytes):
            yield source
        else:
            stream = source
            for chunk in iter(lambda: stream.read(65536), b""):
                yield chunk
        yield suffix

    return {
        "headers": {
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Content-Length": str(len(prefix) + size + len(suffix)),
        },
        "content": chunks(),
    }
