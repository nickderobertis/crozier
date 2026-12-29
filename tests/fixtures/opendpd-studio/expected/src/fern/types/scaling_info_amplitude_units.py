

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScalingInfoAmplitudeUnits(enum.StrEnum):
    NORMALIZED = "normalized"
    VOLTS = "volts"
    UNKNOWN = "unknown"

    def visit(
        self,
        normalized: typing.Callable[[], T_Result],
        volts: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScalingInfoAmplitudeUnits.NORMALIZED:
            return normalized()
        if self is ScalingInfoAmplitudeUnits.VOLTS:
            return volts()
        if self is ScalingInfoAmplitudeUnits.UNKNOWN:
            return unknown()
