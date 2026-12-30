

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageServiceV1UploadFileResponse(UniversalBaseModel):
    object_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectName"),
        pydantic.Field(alias="objectName", description="OSS 对象键"),
    ] = None
    """
    OSS 对象键
    """

    presigned_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="presignedUrl"),
        pydantic.Field(alias="presignedUrl", description="预签名上传链接"),
    ] = None
    """
    预签名上传链接
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
