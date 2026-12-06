

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RealtimeSessionCreateRequestInputAudioTranscription(UniversalBaseModel):
    """
    Configuration for input audio transcription, defaults to off and can be  set to `null` to turn off once on. Input audio transcription is not native to the model, since the model consumes audio directly. Transcription runs  asynchronously through [OpenAI Whisper transcription](https://platform.openai.com/docs/api-reference/audio/createTranscription) and should be treated as rough guidance rather than the representation understood by the model. The client can optionally set the language and prompt for transcription, these fields will be passed to the Whisper API.
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    The model to use for transcription, `whisper-1` is the only currently 
    supported model.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The language of the input audio. Supplying the input language in
    [ISO-639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) (e.g. `en`) format
    will improve accuracy and latency.
    """

    prompt: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional text to guide the model's style or continue a previous audio
    segment. The [prompt](/docs/guides/speech-to-text#prompting) should match
    the audio language.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
