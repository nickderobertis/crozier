

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageServiceV1StorageObject(UniversalBaseModel):
    """
    对象存储对象
    """

    bucket_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bucketName"),
        pydantic.Field(alias="bucketName", description="目标文件桶名称"),
    ] = None
    """
    目标文件桶名称
    """

    file_directory: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileDirectory"),
        pydantic.Field(
            alias="fileDirectory", description="存储目录（如 'user/1001/avatar/'），服务端会在此目录下生成唯一文件名"
        ),
    ] = None
    """
    存储目录（如 'user/1001/avatar/'），服务端会在此目录下生成唯一文件名
    """

    object_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectName"),
        pydantic.Field(
            alias="objectName",
            description="OSS 对象键（完整路径，如 'user/1001/avatar.jpg'）。若未提供，服务端将自动生成。",
        ),
    ] = None
    """
    OSS 对象键（完整路径，如 'user/1001/avatar.jpg'）。若未提供，服务端将自动生成。
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
