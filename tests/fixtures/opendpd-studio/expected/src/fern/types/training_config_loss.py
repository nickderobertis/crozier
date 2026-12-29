

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrainingConfigLoss(enum.StrEnum):
    L2 = "l2"
    L1 = "l1"

    def visit(self, l2: typing.Callable[[], T_Result], l1: typing.Callable[[], T_Result]) -> T_Result:
        if self is TrainingConfigLoss.L2:
            return l2()
        if self is TrainingConfigLoss.L1:
            return l1()
