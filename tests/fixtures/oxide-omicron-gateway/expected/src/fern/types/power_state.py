

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PowerState(enum.StrEnum):
    """
    See RFD 81.

    This enum only lists power states the SP is able to control; higher power states are controlled by ignition.
    """

    A0 = "A0"
    A1 = "A1"
    A2 = "A2"

    def visit(
        self, a0: typing.Callable[[], T_Result], a1: typing.Callable[[], T_Result], a2: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PowerState.A0:
            return a0()
        if self is PowerState.A1:
            return a1()
        if self is PowerState.A2:
            return a2()
