

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .note_input_color import NoteInputColor


class NoteInput(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional — generated if omitted
    """

    title: typing.Optional[str] = None
    content: typing.Optional[str] = None
    color: typing.Optional[NoteInputColor] = None
    pinned: typing.Optional[bool] = None
    archived: typing.Optional[bool] = None
    trashed: typing.Optional[bool] = None
    checklist_mode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="checklistMode"), pydantic.Field(alias="checklistMode")
    ] = None
    sort_order: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sortOrder"), pydantic.Field(alias="sortOrder")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
