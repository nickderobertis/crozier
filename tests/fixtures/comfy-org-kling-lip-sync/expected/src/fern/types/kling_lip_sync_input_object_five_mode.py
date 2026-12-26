

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KlingLipSyncInputObjectFiveMode(enum.StrEnum):
    AUDIO2VIDEO = "audio2video"

    def visit(self, audio2video: typing.Callable[[], T_Result]) -> T_Result:
        if self is KlingLipSyncInputObjectFiveMode.AUDIO2VIDEO:
            return audio2video()
