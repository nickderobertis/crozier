

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Round(enum.StrEnum):
    FIVE = "five"
    NONE = "none"
    ONE = "one"
    TEN = "ten"

    def visit(
        self,
        five: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        one: typing.Callable[[], T_Result],
        ten: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Round.FIVE:
            return five()
        if self is Round.NONE:
            return none()
        if self is Round.ONE:
            return one()
        if self is Round.TEN:
            return ten()
