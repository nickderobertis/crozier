

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_request_message_content_part_audio_input_audio_format import (
    ChatCompletionRequestMessageContentPartAudioInputAudioFormat,
)


class ChatCompletionRequestMessageContentPartAudioInputAudio(UniversalBaseModel):
    data: str = pydantic.Field()
    """
    Base64 encoded audio data.
    """

    format: ChatCompletionRequestMessageContentPartAudioInputAudioFormat = pydantic.Field()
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
