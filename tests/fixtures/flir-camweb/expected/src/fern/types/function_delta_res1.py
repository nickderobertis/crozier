

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FunctionDeltaRes1(enum.StrEnum):
    VALUE = "value"
    MAX = "max"
    MIN = "min"
    AVG = "avg"

    def visit(
        self,
        value: typing.Callable[[], T_Result],
        max: typing.Callable[[], T_Result],
        min: typing.Callable[[], T_Result],
        avg: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FunctionDeltaRes1.VALUE:
            return value()
        if self is FunctionDeltaRes1.MAX:
            return max()
        if self is FunctionDeltaRes1.MIN:
            return min()
        if self is FunctionDeltaRes1.AVG:
            return avg()
