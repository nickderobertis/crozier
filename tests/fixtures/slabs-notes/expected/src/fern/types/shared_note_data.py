

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_attachment import PublicAttachment
from .shared_note_data_color import SharedNoteDataColor


class SharedNoteData(UniversalBaseModel):
    title: typing.Optional[str] = None
    content: typing.Optional[str] = None
    checklist_mode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="checklistMode"), pydantic.Field(alias="checklistMode")
    ] = None
    color: typing.Optional[SharedNoteDataColor] = None
    attachments: typing.Optional[typing.List[PublicAttachment]] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
