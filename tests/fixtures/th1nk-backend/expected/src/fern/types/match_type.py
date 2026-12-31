

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MatchType(enum.StrEnum):
    """
    Defines how the search match the value.
    """

    CONTAINS = "CONTAINS"
    EQUALS = "EQUALS"

    def visit(self, contains: typing.Callable[[], T_Result], equals: typing.Callable[[], T_Result]) -> T_Result:
        if self is MatchType.CONTAINS:
            return contains()
        if self is MatchType.EQUALS:
            return equals()
