

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RealtimeServerEventConversationItemInputAudioTranscriptionFailedError(UniversalBaseModel):
    """
    Details of the transcription error.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of error.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error code, if any.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable error message.
    """

    param: typing.Optional[str] = pydantic.Field(default=None)
    """
    Parameter related to the error, if any.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
