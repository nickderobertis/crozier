

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HistoryPointSplit(enum.StrEnum):
    VAL = "val"
    TEST = "test"

    def visit(self, val: typing.Callable[[], T_Result], test: typing.Callable[[], T_Result]) -> T_Result:
        if self is HistoryPointSplit.VAL:
            return val()
        if self is HistoryPointSplit.TEST:
            return test()
