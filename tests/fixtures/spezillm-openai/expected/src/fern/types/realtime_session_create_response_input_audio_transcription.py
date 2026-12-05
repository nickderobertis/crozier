

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RealtimeSessionCreateResponseInputAudioTranscription(UniversalBaseModel):
    """
    Configuration for input audio transcription, defaults to off and can be
    set to `null` to turn off once on. Input audio transcription is not native
    to the model, since the model consumes audio directly. Transcription runs
    asynchronously through Whisper and should be treated as rough guidance
    rather than the representation understood by the model.
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    The model to use for transcription, `whisper-1` is the only currently 
    supported model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
