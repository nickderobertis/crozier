

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KlingLipSyncMode(enum.StrEnum):
    """
    Video Generation Mode. text2video: Text-to-video generation mode; audio2video: Audio-to-video generation mode
    """

    TEXT2VIDEO = "text2video"
    AUDIO2VIDEO = "audio2video"

    def visit(self, text2video: typing.Callable[[], T_Result], audio2video: typing.Callable[[], T_Result]) -> T_Result:
        if self is KlingLipSyncMode.TEXT2VIDEO:
            return text2video()
        if self is KlingLipSyncMode.AUDIO2VIDEO:
            return audio2video()
