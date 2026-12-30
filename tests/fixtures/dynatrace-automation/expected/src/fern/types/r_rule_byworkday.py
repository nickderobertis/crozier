

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RRuleByworkday(enum.StrEnum):
    WORKING = "WORKING"
    HOLIDAYS = "HOLIDAYS"
    OFF = "OFF"

    def visit(
        self,
        working: typing.Callable[[], T_Result],
        holidays: typing.Callable[[], T_Result],
        off: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RRuleByworkday.WORKING:
            return working()
        if self is RRuleByworkday.HOLIDAYS:
            return holidays()
        if self is RRuleByworkday.OFF:
            return off()
