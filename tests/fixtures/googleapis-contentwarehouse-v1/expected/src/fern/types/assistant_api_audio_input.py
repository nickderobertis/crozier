

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_audio_input_environment import AssistantApiAudioInputEnvironment
from .assistant_api_audio_input_quality import AssistantApiAudioInputQuality


class AssistantApiAudioInput(UniversalBaseModel):
    """
    These capabilities represent the audio input features associated with the device. This includes what kind of audio input the device can handle, and what the privacy circumstances of that input are.
    """

    environment: typing.Optional[AssistantApiAudioInputEnvironment] = None
    quality: typing.Optional[AssistantApiAudioInputQuality] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
