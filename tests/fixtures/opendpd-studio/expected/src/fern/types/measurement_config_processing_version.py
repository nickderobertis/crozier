

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasurementConfigProcessingVersion(enum.StrEnum):
    MEASUREMENT_INTEGER_V1 = "measurement-integer-v1"
    MEASUREMENT_FRACTIONAL_V2 = "measurement-fractional-v2"

    def visit(
        self,
        measurement_integer_v1: typing.Callable[[], T_Result],
        measurement_fractional_v2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MeasurementConfigProcessingVersion.MEASUREMENT_INTEGER_V1:
            return measurement_integer_v1()
        if self is MeasurementConfigProcessingVersion.MEASUREMENT_FRACTIONAL_V2:
            return measurement_fractional_v2()
