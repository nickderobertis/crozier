

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class JournalEntryType(UniversalBaseModel):
    """
    A selectable journal entry type — the code and the Swedish Lifecare label.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type code
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Human-readable Swedish label (the Lifecare 'Typ' value)"),
    ] = None
    """
    Human-readable Swedish label (the Lifecare 'Typ' value)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
