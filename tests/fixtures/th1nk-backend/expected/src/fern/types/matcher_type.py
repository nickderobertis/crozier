

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MatcherType(enum.StrEnum):
    """
    Defines how the search match the value.
    """

    CONTAINS = "CONTAINS"
    EQUALS = "EQUALS"

    def visit(self, contains: typing.Callable[[], T_Result], equals: typing.Callable[[], T_Result]) -> T_Result:
        if self is MatcherType.CONTAINS:
            return contains()
        if self is MatcherType.EQUALS:
            return equals()
