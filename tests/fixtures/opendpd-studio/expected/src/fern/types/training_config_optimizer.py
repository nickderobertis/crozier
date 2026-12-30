

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrainingConfigOptimizer(enum.StrEnum):
    ADAMW = "adamw"
    ADAM = "adam"
    SGD = "sgd"
    RMSPROP = "rmsprop"

    def visit(
        self,
        adamw: typing.Callable[[], T_Result],
        adam: typing.Callable[[], T_Result],
        sgd: typing.Callable[[], T_Result],
        rmsprop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrainingConfigOptimizer.ADAMW:
            return adamw()
        if self is TrainingConfigOptimizer.ADAM:
            return adam()
        if self is TrainingConfigOptimizer.SGD:
            return sgd()
        if self is TrainingConfigOptimizer.RMSPROP:
            return rmsprop()
