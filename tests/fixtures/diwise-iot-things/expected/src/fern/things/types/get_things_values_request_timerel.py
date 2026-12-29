

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetThingsValuesRequestTimerel(enum.StrEnum):
    BEFORE = "before"
    AFTER = "after"
    BETWEEN = "between"

    def visit(
        self,
        before: typing.Callable[[], T_Result],
        after: typing.Callable[[], T_Result],
        between: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetThingsValuesRequestTimerel.BEFORE:
            return before()
        if self is GetThingsValuesRequestTimerel.AFTER:
            return after()
        if self is GetThingsValuesRequestTimerel.BETWEEN:
            return between()
