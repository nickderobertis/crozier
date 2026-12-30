

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attachment import Attachment
from .note_color import NoteColor


class Note(UniversalBaseModel):
    id: typing.Optional[str] = None
    title: typing.Optional[str] = None
    content: typing.Optional[str] = None
    color: typing.Optional[NoteColor] = None
    pinned: typing.Optional[bool] = None
    archived: typing.Optional[bool] = None
    trashed: typing.Optional[bool] = None
    trashed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="trashedAt"), pydantic.Field(alias="trashedAt")
    ] = None
    checklist_mode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="checklistMode"), pydantic.Field(alias="checklistMode")
    ] = None
    sort_order: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sortOrder"), pydantic.Field(alias="sortOrder")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    version: typing.Optional[int] = None
    tags: typing.Optional[typing.List[str]] = None
    attachments: typing.Optional[typing.List[Attachment]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
