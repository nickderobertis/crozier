

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSpeedProtoUnit(enum.StrEnum):
    """
    Mapfacts only allows unit to be KILOMETERS_PER_HOUR.
    """

    UNIT_UNKNOWN = "UNIT_UNKNOWN"
    MILES_PER_HOUR = "MILES_PER_HOUR"
    KILOMETERS_PER_HOUR = "KILOMETERS_PER_HOUR"

    def visit(
        self,
        unit_unknown: typing.Callable[[], T_Result],
        miles_per_hour: typing.Callable[[], T_Result],
        kilometers_per_hour: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSpeedProtoUnit.UNIT_UNKNOWN:
            return unit_unknown()
        if self is GeostoreSpeedProtoUnit.MILES_PER_HOUR:
            return miles_per_hour()
        if self is GeostoreSpeedProtoUnit.KILOMETERS_PER_HOUR:
            return kilometers_per_hour()
