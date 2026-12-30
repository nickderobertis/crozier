

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiAudioOutputMediaTtsMixable(enum.StrEnum):
    MEDIA_TTS_MIXABLE_UNKNOWN = "MEDIA_TTS_MIXABLE_UNKNOWN"
    MEDIA_TTS_MIXABLE_NOT_SUPPORTED = "MEDIA_TTS_MIXABLE_NOT_SUPPORTED"
    MEDIA_TTS_MIXABLE_SUPPORTED = "MEDIA_TTS_MIXABLE_SUPPORTED"

    def visit(
        self,
        media_tts_mixable_unknown: typing.Callable[[], T_Result],
        media_tts_mixable_not_supported: typing.Callable[[], T_Result],
        media_tts_mixable_supported: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiAudioOutputMediaTtsMixable.MEDIA_TTS_MIXABLE_UNKNOWN:
            return media_tts_mixable_unknown()
        if self is AssistantApiAudioOutputMediaTtsMixable.MEDIA_TTS_MIXABLE_NOT_SUPPORTED:
            return media_tts_mixable_not_supported()
        if self is AssistantApiAudioOutputMediaTtsMixable.MEDIA_TTS_MIXABLE_SUPPORTED:
            return media_tts_mixable_supported()
