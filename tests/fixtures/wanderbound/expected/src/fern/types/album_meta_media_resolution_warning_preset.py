

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlbumMetaMediaResolutionWarningPreset(enum.StrEnum):
    OFF = "off"
    RELAXED = "relaxed"
    PRINT = "print"

    def visit(
        self,
        off: typing.Callable[[], T_Result],
        relaxed: typing.Callable[[], T_Result],
        print: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlbumMetaMediaResolutionWarningPreset.OFF:
            return off()
        if self is AlbumMetaMediaResolutionWarningPreset.RELAXED:
            return relaxed()
        if self is AlbumMetaMediaResolutionWarningPreset.PRINT:
            return print()
