

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetThingsIdRequestTimerel(enum.StrEnum):
    BEFORE = "before"
    AFTER = "after"
    BETWEEN = "between"

    def visit(
        self,
        before: typing.Callable[[], T_Result],
        after: typing.Callable[[], T_Result],
        between: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetThingsIdRequestTimerel.BEFORE:
            return before()
        if self is GetThingsIdRequestTimerel.AFTER:
            return after()
        if self is GetThingsIdRequestTimerel.BETWEEN:
            return between()
