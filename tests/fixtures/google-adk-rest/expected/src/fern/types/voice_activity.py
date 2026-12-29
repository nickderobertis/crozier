

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .voice_activity_type import VoiceActivityType


class VoiceActivity(UniversalBaseModel):
    """
    Voice activity signal.
    """

    voice_activity_type: typing_extensions.Annotated[
        typing.Optional[VoiceActivityType],
        FieldMetadata(alias="voiceActivityType"),
        pydantic.Field(alias="voiceActivityType", description="The type of the voice activity signal."),
    ] = None
    """
    The type of the voice activity signal.
    """

    audio_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="audioOffset"),
        pydantic.Field(
            alias="audioOffset",
            description="The time voice activity detected in audio time, relative to the start of the audio stream.",
        ),
    ] = None
    """
    The time voice activity detected in audio time, relative to the start of the audio stream.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
