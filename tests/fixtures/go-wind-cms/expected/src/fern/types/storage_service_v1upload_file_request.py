

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .storage_service_v1presign_option import StorageServiceV1PresignOption
from .storage_service_v1storage_object import StorageServiceV1StorageObject


class StorageServiceV1UploadFileRequest(UniversalBaseModel):
    storage_object: typing_extensions.Annotated[
        typing.Optional[StorageServiceV1StorageObject],
        FieldMetadata(alias="storageObject"),
        pydantic.Field(alias="storageObject"),
    ] = None
    file: typing.Optional[str] = pydantic.Field(default=None)
    """
    直接上传的文件内容（内联字节）
    """

    presign: typing.Optional[StorageServiceV1PresignOption] = None
    source_file_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceFileName"),
        pydantic.Field(alias="sourceFileName", description="原文件文件名"),
    ] = None
    """
    原文件文件名
    """

    mime: typing.Optional[str] = pydantic.Field(default=None)
    """
    文件的MIME类型
    """

    size: typing.Optional[str] = pydantic.Field(default=None)
    """
    文件大小（字节）
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tenantId"),
        pydantic.Field(alias="tenantId", description="租户ID，0代表系统全局角色"),
    ] = None
    """
    租户ID，0代表系统全局角色
    """

    user_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="用户ID")
    ] = None
    """
    用户ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
