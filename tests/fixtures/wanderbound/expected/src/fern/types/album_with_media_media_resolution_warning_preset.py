

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlbumWithMediaMediaResolutionWarningPreset(enum.StrEnum):
    OFF = "off"
    RELAXED = "relaxed"
    PRINT = "print"

    def visit(
        self,
        off: typing.Callable[[], T_Result],
        relaxed: typing.Callable[[], T_Result],
        print: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlbumWithMediaMediaResolutionWarningPreset.OFF:
            return off()
        if self is AlbumWithMediaMediaResolutionWarningPreset.RELAXED:
            return relaxed()
        if self is AlbumWithMediaMediaResolutionWarningPreset.PRINT:
            return print()
