

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalStageSymbol(enum.StrEnum):
    X = "x"
    U = "u"
    Y = "y"

    def visit(
        self, x: typing.Callable[[], T_Result], u: typing.Callable[[], T_Result], y: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SignalStageSymbol.X:
            return x()
        if self is SignalStageSymbol.U:
            return u()
        if self is SignalStageSymbol.Y:
            return y()
