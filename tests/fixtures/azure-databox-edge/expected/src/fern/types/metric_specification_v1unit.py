

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetricSpecificationV1Unit(enum.StrEnum):
    """
    Metric units.
    """

    NOT_SPECIFIED = "NotSpecified"
    PERCENT = "Percent"
    COUNT = "Count"
    SECONDS = "Seconds"
    MILLISECONDS = "Milliseconds"
    BYTES = "Bytes"
    BYTES_PER_SECOND = "BytesPerSecond"
    COUNT_PER_SECOND = "CountPerSecond"

    def visit(
        self,
        not_specified: typing.Callable[[], T_Result],
        percent: typing.Callable[[], T_Result],
        count: typing.Callable[[], T_Result],
        seconds: typing.Callable[[], T_Result],
        milliseconds: typing.Callable[[], T_Result],
        bytes: typing.Callable[[], T_Result],
        bytes_per_second: typing.Callable[[], T_Result],
        count_per_second: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetricSpecificationV1Unit.NOT_SPECIFIED:
            return not_specified()
        if self is MetricSpecificationV1Unit.PERCENT:
            return percent()
        if self is MetricSpecificationV1Unit.COUNT:
            return count()
        if self is MetricSpecificationV1Unit.SECONDS:
            return seconds()
        if self is MetricSpecificationV1Unit.MILLISECONDS:
            return milliseconds()
        if self is MetricSpecificationV1Unit.BYTES:
            return bytes()
        if self is MetricSpecificationV1Unit.BYTES_PER_SECOND:
            return bytes_per_second()
        if self is MetricSpecificationV1Unit.COUNT_PER_SECOND:
            return count_per_second()
