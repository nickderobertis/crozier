

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FunctionSpotValueValid(enum.StrEnum):
    EQUAL_TO = "="
    LESS_THAN = "<"
    GREATER_THAN = ">"
    U = "U"

    def visit(
        self,
        equal_to: typing.Callable[[], T_Result],
        less_than: typing.Callable[[], T_Result],
        greater_than: typing.Callable[[], T_Result],
        u: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FunctionSpotValueValid.EQUAL_TO:
            return equal_to()
        if self is FunctionSpotValueValid.LESS_THAN:
            return less_than()
        if self is FunctionSpotValueValid.GREATER_THAN:
            return greater_than()
        if self is FunctionSpotValueValid.U:
            return u()
