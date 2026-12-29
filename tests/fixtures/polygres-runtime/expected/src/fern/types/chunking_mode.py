

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChunkingMode(enum.StrEnum):
    AUTOMATIC = "automatic"
    CUSTOM = "custom"
    OFF = "off"

    def visit(
        self,
        automatic: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
        off: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChunkingMode.AUTOMATIC:
            return automatic()
        if self is ChunkingMode.CUSTOM:
            return custom()
        if self is ChunkingMode.OFF:
            return off()
