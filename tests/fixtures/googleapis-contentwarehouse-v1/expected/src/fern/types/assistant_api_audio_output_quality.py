

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiAudioOutputQuality(enum.StrEnum):
    VOICE_QUALITY = "VOICE_QUALITY"
    MUSIC_QUALITY = "MUSIC_QUALITY"

    def visit(
        self, voice_quality: typing.Callable[[], T_Result], music_quality: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssistantApiAudioOutputQuality.VOICE_QUALITY:
            return voice_quality()
        if self is AssistantApiAudioOutputQuality.MUSIC_QUALITY:
            return music_quality()
