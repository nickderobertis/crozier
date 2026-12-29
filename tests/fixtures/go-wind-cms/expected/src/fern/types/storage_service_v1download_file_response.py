

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageServiceV1DownloadFileResponse(UniversalBaseModel):
    """
    文件下载响应
    """

    file: typing.Optional[str] = pydantic.Field(default=None)
    """
    直接返回文件字节（小文件或同步场景）
    """

    download_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="downloadUrl"),
        pydantic.Field(alias="downloadUrl", description="预签名 URL（大文件或异步下载）"),
    ] = None
    """
    预签名 URL（大文件或异步下载）
    """

    source_file_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceFileName"),
        pydantic.Field(alias="sourceFileName", description="原始文件名，客户端用于保存或显示"),
    ] = None
    """
    原始文件名，客户端用于保存或显示
    """

    mime: typing.Optional[str] = pydantic.Field(default=None)
    """
    MIME 类型，默认 application/octet-stream
    """

    size: typing.Optional[str] = pydantic.Field(default=None)
    """
    文件大小（字节），可用于进度或校验
    """

    checksum: typing.Optional[str] = pydantic.Field(default=None)
    """
    可选，文件校验（如 MD5 或 SHA256）
    """

    storage_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="storagePath"),
        pydantic.Field(alias="storagePath", description="可选，后端存储位置或 key"),
    ] = None
    """
    可选，后端存储位置或 key
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="可选，最后修改时间"),
    ] = None
    """
    可选，最后修改时间
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
