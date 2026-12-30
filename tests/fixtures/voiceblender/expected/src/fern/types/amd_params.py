

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AmdParams(UniversalBaseModel):
    initial_silence_timeout: typing.Optional[int] = pydantic.Field(default=None)
    """
    Max milliseconds of silence before declaring no_speech
    """

    greeting_duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Speech duration threshold (ms) above which answerer is classified as machine
    """

    after_greeting_silence: typing.Optional[int] = pydantic.Field(default=None)
    """
    Silence duration (ms) after initial speech to declare human
    """

    total_analysis_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    Max analysis window in milliseconds. A threshold longer than this window suppresses that verdict; a window shorter than all of initial_silence_timeout, greeting_duration and after_greeting_silence is rejected, since the call could only end not_sure.
    """

    minimum_word_length: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minimum speech burst duration (ms) to count as a word
    """

    beep_timeout: typing.Optional[int] = pydantic.Field(default=None)
    """
    Max time (ms) to wait for the voicemail beep after machine detection. 0 or omitted = disabled.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
