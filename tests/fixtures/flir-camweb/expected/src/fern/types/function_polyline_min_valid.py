

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FunctionPolylineMinValid(enum.StrEnum):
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
        if self is FunctionPolylineMinValid.EQUAL_TO:
            return equal_to()
        if self is FunctionPolylineMinValid.LESS_THAN:
            return less_than()
        if self is FunctionPolylineMinValid.GREATER_THAN:
            return greater_than()
        if self is FunctionPolylineMinValid.U:
            return u()
