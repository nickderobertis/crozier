

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TableSpecFunction(enum.StrEnum):
    SIGMOID = "sigmoid"
    TANH = "tanh"

    def visit(self, sigmoid: typing.Callable[[], T_Result], tanh: typing.Callable[[], T_Result]) -> T_Result:
        if self is TableSpecFunction.SIGMOID:
            return sigmoid()
        if self is TableSpecFunction.TANH:
            return tanh()
