

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IntegerPropertyOptionsOrderedRanking(enum.StrEnum):
    """
    Used to specify the ordered ranking for the integer. Can only be used if isRepeatable is false.
    """

    NO_ORDER = "NO_ORDER"
    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"

    def visit(
        self,
        no_order: typing.Callable[[], T_Result],
        ascending: typing.Callable[[], T_Result],
        descending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IntegerPropertyOptionsOrderedRanking.NO_ORDER:
            return no_order()
        if self is IntegerPropertyOptionsOrderedRanking.ASCENDING:
            return ascending()
        if self is IntegerPropertyOptionsOrderedRanking.DESCENDING:
            return descending()
