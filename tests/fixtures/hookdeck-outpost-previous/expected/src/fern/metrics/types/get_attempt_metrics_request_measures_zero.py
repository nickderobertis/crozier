

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAttemptMetricsRequestMeasuresZero(enum.StrEnum):
    COUNT = "count"
    SUCCESSFUL_COUNT = "successful_count"
    FAILED_COUNT = "failed_count"
    ERROR_RATE = "error_rate"
    FIRST_ATTEMPT_COUNT = "first_attempt_count"
    RETRY_COUNT = "retry_count"
    MANUAL_RETRY_COUNT = "manual_retry_count"
    AVG_ATTEMPT_NUMBER = "avg_attempt_number"
    RATE = "rate"
    SUCCESSFUL_RATE = "successful_rate"
    FAILED_RATE = "failed_rate"

    def visit(
        self,
        count: typing.Callable[[], T_Result],
        successful_count: typing.Callable[[], T_Result],
        failed_count: typing.Callable[[], T_Result],
        error_rate: typing.Callable[[], T_Result],
        first_attempt_count: typing.Callable[[], T_Result],
        retry_count: typing.Callable[[], T_Result],
        manual_retry_count: typing.Callable[[], T_Result],
        avg_attempt_number: typing.Callable[[], T_Result],
        rate: typing.Callable[[], T_Result],
        successful_rate: typing.Callable[[], T_Result],
        failed_rate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAttemptMetricsRequestMeasuresZero.COUNT:
            return count()
        if self is GetAttemptMetricsRequestMeasuresZero.SUCCESSFUL_COUNT:
            return successful_count()
        if self is GetAttemptMetricsRequestMeasuresZero.FAILED_COUNT:
            return failed_count()
        if self is GetAttemptMetricsRequestMeasuresZero.ERROR_RATE:
            return error_rate()
        if self is GetAttemptMetricsRequestMeasuresZero.FIRST_ATTEMPT_COUNT:
            return first_attempt_count()
        if self is GetAttemptMetricsRequestMeasuresZero.RETRY_COUNT:
            return retry_count()
        if self is GetAttemptMetricsRequestMeasuresZero.MANUAL_RETRY_COUNT:
            return manual_retry_count()
        if self is GetAttemptMetricsRequestMeasuresZero.AVG_ATTEMPT_NUMBER:
            return avg_attempt_number()
        if self is GetAttemptMetricsRequestMeasuresZero.RATE:
            return rate()
        if self is GetAttemptMetricsRequestMeasuresZero.SUCCESSFUL_RATE:
            return successful_rate()
        if self is GetAttemptMetricsRequestMeasuresZero.FAILED_RATE:
            return failed_rate()
