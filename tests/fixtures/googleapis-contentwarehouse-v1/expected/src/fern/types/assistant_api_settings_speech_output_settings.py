

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_speech_output_settings_speech_output import (
    AssistantApiSettingsSpeechOutputSettingsSpeechOutput,
)


class AssistantApiSettingsSpeechOutputSettings(UniversalBaseModel):
    """
    Settings related to TTS output.
    """

    speech_output: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsSpeechOutputSettingsSpeechOutput],
        FieldMetadata(alias="speechOutput"),
        pydantic.Field(alias="speechOutput"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
