

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreDimensionProtoUnit(enum.StrEnum):
    UNIT_UNKNOWN = "UNIT_UNKNOWN"
    METERS = "METERS"
    FEET = "FEET"

    def visit(
        self,
        unit_unknown: typing.Callable[[], T_Result],
        meters: typing.Callable[[], T_Result],
        feet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreDimensionProtoUnit.UNIT_UNKNOWN:
            return unit_unknown()
        if self is GeostoreDimensionProtoUnit.METERS:
            return meters()
        if self is GeostoreDimensionProtoUnit.FEET:
            return feet()
