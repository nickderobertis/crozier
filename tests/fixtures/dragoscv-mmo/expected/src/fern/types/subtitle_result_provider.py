

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubtitleResultProvider(enum.StrEnum):
    OPENSUBTITLES = "opensubtitles"
    ADDIC7ED = "addic7ed"

    def visit(self, opensubtitles: typing.Callable[[], T_Result], addic7ed: typing.Callable[[], T_Result]) -> T_Result:
        if self is SubtitleResultProvider.OPENSUBTITLES:
            return opensubtitles()
        if self is SubtitleResultProvider.ADDIC7ED:
            return addic7ed()
