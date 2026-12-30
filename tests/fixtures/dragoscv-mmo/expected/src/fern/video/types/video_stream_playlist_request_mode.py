

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VideoStreamPlaylistRequestMode(enum.StrEnum):
    REMUX = "remux"
    AUDIO_TRANSCODE = "audio-transcode"
    FULL_TRANSCODE = "full-transcode"

    def visit(
        self,
        remux: typing.Callable[[], T_Result],
        audio_transcode: typing.Callable[[], T_Result],
        full_transcode: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoStreamPlaylistRequestMode.REMUX:
            return remux()
        if self is VideoStreamPlaylistRequestMode.AUDIO_TRANSCODE:
            return audio_transcode()
        if self is VideoStreamPlaylistRequestMode.FULL_TRANSCODE:
            return full_transcode()
