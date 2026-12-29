

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextRecallStatus(enum.StrEnum):
    PASSING = "passing"
    FAILING = "failing"
    EMPTY_EXACT = "empty_exact"

    def visit(
        self,
        passing: typing.Callable[[], T_Result],
        failing: typing.Callable[[], T_Result],
        empty_exact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextRecallStatus.PASSING:
            return passing()
        if self is ContextRecallStatus.FAILING:
            return failing()
        if self is ContextRecallStatus.EMPTY_EXACT:
            return empty_exact()
