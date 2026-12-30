

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreWeightComparisonProtoComparison(enum.StrEnum):
    COMPARISONOPERATOR_UNKNOWN = "COMPARISONOPERATOR_UNKNOWN"
    LESS_THAN = "LESS_THAN"
    GREATER_THAN = "GREATER_THAN"

    def visit(
        self,
        comparisonoperator_unknown: typing.Callable[[], T_Result],
        less_than: typing.Callable[[], T_Result],
        greater_than: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreWeightComparisonProtoComparison.COMPARISONOPERATOR_UNKNOWN:
            return comparisonoperator_unknown()
        if self is GeostoreWeightComparisonProtoComparison.LESS_THAN:
            return less_than()
        if self is GeostoreWeightComparisonProtoComparison.GREATER_THAN:
            return greater_than()
