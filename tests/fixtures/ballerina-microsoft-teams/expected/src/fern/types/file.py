

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .file_hashes import FileHashes


class File(UniversalBaseModel):
    processing_metadata: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="processingMetadata"), pydantic.Field(alias="processingMetadata")
    ] = None
    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    hashes: typing.Optional[FileHashes] = pydantic.Field(default=None)
    """
    Hashes of the file's binary content, if available. Read-only
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(
            alias="mimeType",
            description="The MIME type for the file. This is determined by logic on the server and might not be the value provided when the file was uploaded. Read-only",
        ),
    ] = None
    """
    The MIME type for the file. This is determined by logic on the server and might not be the value provided when the file was uploaded. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
