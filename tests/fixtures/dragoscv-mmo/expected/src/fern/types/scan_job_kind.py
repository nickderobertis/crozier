

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScanJobKind(enum.StrEnum):
    AUDIO = "audio"
    VIDEO = "video"

    def visit(self, audio: typing.Callable[[], T_Result], video: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScanJobKind.AUDIO:
            return audio()
        if self is ScanJobKind.VIDEO:
            return video()
