

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AlbumUpdateMediaResolutionWarningPreset(enum.StrEnum):
    OFF = "off"
    RELAXED = "relaxed"
    PRINT = "print"

    def visit(
        self,
        off: typing.Callable[[], T_Result],
        relaxed: typing.Callable[[], T_Result],
        print: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlbumUpdateMediaResolutionWarningPreset.OFF:
            return off()
        if self is AlbumUpdateMediaResolutionWarningPreset.RELAXED:
            return relaxed()
        if self is AlbumUpdateMediaResolutionWarningPreset.PRINT:
            return print()
