

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AmountAggregationTimePeriodMethod(enum.StrEnum):
    """
    * PER_SINGLE_MATCH - Apply the limit to each listed entity
    * ACROSS_ALL_MATCHES - Apply the limit to the sum of all listed entities
    """

    PER_SINGLE_MATCH = "PER_SINGLE_MATCH"
    ACROSS_ALL_MATCHES = "ACROSS_ALL_MATCHES"

    def visit(
        self, per_single_match: typing.Callable[[], T_Result], across_all_matches: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AmountAggregationTimePeriodMethod.PER_SINGLE_MATCH:
            return per_single_match()
        if self is AmountAggregationTimePeriodMethod.ACROSS_ALL_MATCHES:
            return across_all_matches()
