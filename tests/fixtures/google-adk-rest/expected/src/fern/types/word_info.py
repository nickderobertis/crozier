

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WordInfo(UniversalBaseModel):
    """
    Information about a single recognized word.
    """

    word: typing.Optional[str] = pydantic.Field(default=None)
    """
    Transcript of the word.
          
    """

    start_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startOffset"),
        pydantic.Field(
            alias="startOffset",
            description="Start offset in time of the word relative to the start of the audio.\n      ",
        ),
    ] = None
    """
    Start offset in time of the word relative to the start of the audio.
          
    """

    end_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endOffset"),
        pydantic.Field(
            alias="endOffset", description="End offset in time of the word relative to the start of the audio.\n      "
        ),
    ] = None
    """
    End offset in time of the word relative to the start of the audio.
          
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
