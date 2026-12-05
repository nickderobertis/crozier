

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .input_audio_format import InputAudioFormat


class InputAudio(UniversalBaseModel):
    data: str = pydantic.Field()
    """
    Base64 encoded audio data.
    """

    format: InputAudioFormat = pydantic.Field()
    """
    The format of the encoded audio data. Currently supports "wav" and "mp3".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
