

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Level(enum.StrEnum):
    LOW = "low"
    HIGH = "high"

    def visit(self, low: typing.Callable[[], T_Result], high: typing.Callable[[], T_Result]) -> T_Result:
        if self is Level.LOW:
            return low()
        if self is Level.HIGH:
            return high()
