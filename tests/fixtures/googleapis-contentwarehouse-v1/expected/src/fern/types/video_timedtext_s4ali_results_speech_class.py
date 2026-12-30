

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoTimedtextS4AliResultsSpeechClass(enum.StrEnum):
    """
    What kind of speech (if any) was detected.
    """

    UNKNOWN = "UNKNOWN"
    NO_SPEECH = "NO_SPEECH"
    HAS_SPEECH_FOR_ASR = "HAS_SPEECH_FOR_ASR"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        no_speech: typing.Callable[[], T_Result],
        has_speech_for_asr: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoTimedtextS4AliResultsSpeechClass.UNKNOWN:
            return unknown()
        if self is VideoTimedtextS4AliResultsSpeechClass.NO_SPEECH:
            return no_speech()
        if self is VideoTimedtextS4AliResultsSpeechClass.HAS_SPEECH_FOR_ASR:
            return has_speech_for_asr()
