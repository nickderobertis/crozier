

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantAccessoryV1AudioOutConfigAudioMode(enum.StrEnum):
    """
    Current audio mode on the device while issuing the query.
    """

    AUDIO_MODE_UNSPECIFIED = "AUDIO_MODE_UNSPECIFIED"
    MUTED = "MUTED"
    SILENT = "SILENT"
    PLAYING = "PLAYING"

    def visit(
        self,
        audio_mode_unspecified: typing.Callable[[], T_Result],
        muted: typing.Callable[[], T_Result],
        silent: typing.Callable[[], T_Result],
        playing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantAccessoryV1AudioOutConfigAudioMode.AUDIO_MODE_UNSPECIFIED:
            return audio_mode_unspecified()
        if self is GoogleAssistantAccessoryV1AudioOutConfigAudioMode.MUTED:
            return muted()
        if self is GoogleAssistantAccessoryV1AudioOutConfigAudioMode.SILENT:
            return silent()
        if self is GoogleAssistantAccessoryV1AudioOutConfigAudioMode.PLAYING:
            return playing()
