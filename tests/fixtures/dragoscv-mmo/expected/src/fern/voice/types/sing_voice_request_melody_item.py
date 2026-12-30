

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class SingVoiceRequestMelodyItem(UniversalBaseModel):
    beat: typing.Optional[float] = None
    duration_beats: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="durationBeats"), pydantic.Field(alias="durationBeats")
    ] = None
    midi_pitch: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="midiPitch"), pydantic.Field(alias="midiPitch")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
