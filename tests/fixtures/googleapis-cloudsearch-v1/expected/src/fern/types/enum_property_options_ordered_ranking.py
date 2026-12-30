

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnumPropertyOptionsOrderedRanking(enum.StrEnum):
    """
    Used to specify the ordered ranking for the enumeration that determines how the integer values provided in the possible EnumValuePairs are used to rank results. If specified, integer values must be provided for all possible EnumValuePair values given for this property. Can only be used if isRepeatable is false.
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
        if self is EnumPropertyOptionsOrderedRanking.NO_ORDER:
            return no_order()
        if self is EnumPropertyOptionsOrderedRanking.ASCENDING:
            return ascending()
        if self is EnumPropertyOptionsOrderedRanking.DESCENDING:
            return descending()
