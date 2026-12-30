

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DavisEventNameMatch(enum.StrEnum):
    """
    Davis event name match choices.
    """

    EQUALS = "equals"
    CONTAINS = "contains"

    def visit(self, equals: typing.Callable[[], T_Result], contains: typing.Callable[[], T_Result]) -> T_Result:
        if self is DavisEventNameMatch.EQUALS:
            return equals()
        if self is DavisEventNameMatch.CONTAINS:
            return contains()
