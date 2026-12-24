

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FileInfo(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    original_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalName"), pydantic.Field(alias="originalName")
    ] = None
    mime_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mimeType"), pydantic.Field(alias="mimeType")
    ] = None
    file_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fileSize"), pydantic.Field(alias="fileSize")
    ] = None
    uploaded_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uploadedBy"), pydantic.Field(alias="uploadedBy")
    ] = None
    uploaded_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="uploadedAt"), pydantic.Field(alias="uploadedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
