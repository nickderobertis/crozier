

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityVidyaVideoLanguageVideoLanguageSpeechClass(enum.StrEnum):
    """
    Type of detected speech.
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
        if self is QualityVidyaVideoLanguageVideoLanguageSpeechClass.UNKNOWN:
            return unknown()
        if self is QualityVidyaVideoLanguageVideoLanguageSpeechClass.NO_SPEECH:
            return no_speech()
        if self is QualityVidyaVideoLanguageVideoLanguageSpeechClass.HAS_SPEECH_FOR_ASR:
            return has_speech_for_asr()
