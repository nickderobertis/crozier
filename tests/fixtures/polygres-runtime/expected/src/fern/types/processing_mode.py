

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProcessingMode(enum.StrEnum):
    AUTOMATIC = "automatic"
    MANUAL = "manual"

    def visit(self, automatic: typing.Callable[[], T_Result], manual: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProcessingMode.AUTOMATIC:
            return automatic()
        if self is ProcessingMode.MANUAL:
            return manual()
