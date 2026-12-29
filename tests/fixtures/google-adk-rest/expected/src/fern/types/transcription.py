

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .word_info import WordInfo


class Transcription(UniversalBaseModel):
    """
    Audio transcription in Server Content.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Transcription text.
    """

    finished: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optional. The bool indicates the end of the transcription.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(alias="languageCode", description="The BCP-47 language code of the transcription."),
    ] = None
    """
    The BCP-47 language code of the transcription.
    """

    speaker_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="speakerLabel"),
        pydantic.Field(
            alias="speakerLabel",
            description='A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2").\n      ',
        ),
    ] = None
    """
    A label identifying the speaker of this audio segment (e.g. "spk_1", "spk_2").
          
    """

    words: typing.Optional[typing.List[WordInfo]] = pydantic.Field(default=None)
    """
    Detailed word-level transcriptions and timing details.
          
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
