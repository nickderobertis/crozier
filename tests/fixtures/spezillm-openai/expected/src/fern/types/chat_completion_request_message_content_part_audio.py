

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_request_message_content_part_audio_input_audio import (
    ChatCompletionRequestMessageContentPartAudioInputAudio,
)


class ChatCompletionRequestMessageContentPartAudio(UniversalBaseModel):
    """
    Learn about [audio inputs](/docs/guides/audio).
    """

    input_audio: ChatCompletionRequestMessageContentPartAudioInputAudio

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
