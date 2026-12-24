

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SortDirection(enum.StrEnum):
    """
    Represents the direction in which to sort the results
    """

    NONE = "None"
    ASCENDING = "Ascending"
    DESCENDING = "Descending"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        ascending: typing.Callable[[], T_Result],
        descending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SortDirection.NONE:
            return none()
        if self is SortDirection.ASCENDING:
            return ascending()
        if self is SortDirection.DESCENDING:
            return descending()
