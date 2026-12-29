

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConfigVoice(UniversalBaseModel):
    """
    Voice input provider and model configuration.
    """

    asr_model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Model to use for voice ASR transcription in provider/model format. Defaults to xiaomi/mimo-v2.5-asr.
    """

    control_model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Model to use for voice control (multimodal) in provider/model format. Defaults to xiaomi/mimo-v2.5.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
