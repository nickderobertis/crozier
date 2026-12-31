

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .journal_entry_type import JournalEntryType


class JournalEntryMetadata(UniversalBaseModel):
    """
    Journal metadata — the provisional catalogue of selectable journal entry types.
    """

    types: typing.Optional[typing.List[JournalEntryType]] = pydantic.Field(default=None)
    """
    Selectable journal entry types
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
