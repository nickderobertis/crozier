

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .note_input import NoteInput
from .sync_change_operation import SyncChangeOperation


class SyncChange(UniversalBaseModel):
    note_id: typing_extensions.Annotated[str, FieldMetadata(alias="noteId"), pydantic.Field(alias="noteId")]
    operation: SyncChangeOperation
    timestamp: int = pydantic.Field()
    """
    Unix timestamp in milliseconds
    """

    data: typing.Optional[NoteInput] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
