

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_chat_completion_request_audio_format import CreateChatCompletionRequestAudioFormat
from .create_chat_completion_request_audio_voice import CreateChatCompletionRequestAudioVoice


class CreateChatCompletionRequestAudio(UniversalBaseModel):
    """
    Parameters for audio output. Required when audio output is requested with
    `modalities: ["audio"]`. [Learn more](/docs/guides/audio).
    """

    voice: CreateChatCompletionRequestAudioVoice = pydantic.Field()
    """
    The voice the model uses to respond. Supported voices are `ash`, `ballad`, `coral`, `sage`, and `verse` (also supported but not recommended are `alloy`, `echo`, and `shimmer`; these voices are less expressive).
    """

    format: CreateChatCompletionRequestAudioFormat = pydantic.Field()
    """
    Specifies the output audio format. Must be one of `wav`, `mp3`, `flac`,
    `opus`, or `pcm16`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
