

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Attachment(UniversalBaseModel):
    id: typing.Optional[str] = None
    note_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="noteId"), pydantic.Field(alias="noteId")
    ] = None
    filename: typing.Optional[str] = None
    mime_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mimeType"), pydantic.Field(alias="mimeType")
    ] = None
    size: typing.Optional[int] = None
    thumbnail_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailPath"),
        pydantic.Field(alias="thumbnailPath", description="Server path to thumbnail file (null if no thumbnail)"),
    ] = None
    """
    Server path to thumbnail file (null if no thumbnail)
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
