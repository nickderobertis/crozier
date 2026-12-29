

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasureFunctionAlarmMeasureFuncRes(enum.StrEnum):
    VALUE_T = "valueT"
    MAX_T = "maxT"
    MIN_T = "minT"
    AVG_T = "avgT"
    ISO_COVERAGE = "isoCoverage"

    def visit(
        self,
        value_t: typing.Callable[[], T_Result],
        max_t: typing.Callable[[], T_Result],
        min_t: typing.Callable[[], T_Result],
        avg_t: typing.Callable[[], T_Result],
        iso_coverage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MeasureFunctionAlarmMeasureFuncRes.VALUE_T:
            return value_t()
        if self is MeasureFunctionAlarmMeasureFuncRes.MAX_T:
            return max_t()
        if self is MeasureFunctionAlarmMeasureFuncRes.MIN_T:
            return min_t()
        if self is MeasureFunctionAlarmMeasureFuncRes.AVG_T:
            return avg_t()
        if self is MeasureFunctionAlarmMeasureFuncRes.ISO_COVERAGE:
            return iso_coverage()
