

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_audio_output_always_on_speaker import AssistantApiAudioOutputAlwaysOnSpeaker
from .assistant_api_audio_output_environment import AssistantApiAudioOutputEnvironment
from .assistant_api_audio_output_media_tts_mixable import AssistantApiAudioOutputMediaTtsMixable
from .assistant_api_audio_output_quality import AssistantApiAudioOutputQuality
from .assistant_api_volume_properties import AssistantApiVolumeProperties


class AssistantApiAudioOutput(UniversalBaseModel):
    """
    These capabilities represent the audio output features associated with the device. This includes what kind of audio output the device can handle, and what the privacy circumstances of that output are.
    """

    always_on_speaker: typing_extensions.Annotated[
        typing.Optional[AssistantApiAudioOutputAlwaysOnSpeaker],
        FieldMetadata(alias="alwaysOnSpeaker"),
        pydantic.Field(alias="alwaysOnSpeaker"),
    ] = None
    environment: typing.Optional[AssistantApiAudioOutputEnvironment] = None
    media_tts_mixable: typing_extensions.Annotated[
        typing.Optional[AssistantApiAudioOutputMediaTtsMixable],
        FieldMetadata(alias="mediaTtsMixable"),
        pydantic.Field(alias="mediaTtsMixable"),
    ] = None
    quality: typing.Optional[AssistantApiAudioOutputQuality] = None
    volume_properties: typing_extensions.Annotated[
        typing.Optional[AssistantApiVolumeProperties],
        FieldMetadata(alias="volumeProperties"),
        pydantic.Field(alias="volumeProperties"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
