

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KlingLipSyncInputObjectThreeMode(enum.StrEnum):
    TEXT2VIDEO = "text2video"

    def visit(self, text2video: typing.Callable[[], T_Result]) -> T_Result:
        if self is KlingLipSyncInputObjectThreeMode.TEXT2VIDEO:
            return text2video()
