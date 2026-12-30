

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalSpecAmplitudeUnits(enum.StrEnum):
    NORMALIZED = "normalized"
    VOLTS = "volts"
    UNKNOWN = "unknown"

    def visit(
        self,
        normalized: typing.Callable[[], T_Result],
        volts: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignalSpecAmplitudeUnits.NORMALIZED:
            return normalized()
        if self is SignalSpecAmplitudeUnits.VOLTS:
            return volts()
        if self is SignalSpecAmplitudeUnits.UNKNOWN:
            return unknown()
