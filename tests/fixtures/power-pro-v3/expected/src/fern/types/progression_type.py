

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProgressionType(enum.StrEnum):
    LINEAR = "LINEAR"
    CYCLE = "CYCLE"

    def visit(self, linear: typing.Callable[[], T_Result], cycle: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProgressionType.LINEAR:
            return linear()
        if self is ProgressionType.CYCLE:
            return cycle()
