

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RadialVelocityQuantityUnit(enum.StrEnum):
    MS = "m / s"
    KM_S = "km / s"

    def visit(self, ms: typing.Callable[[], T_Result], km_s: typing.Callable[[], T_Result]) -> T_Result:
        if self is RadialVelocityQuantityUnit.MS:
            return ms()
        if self is RadialVelocityQuantityUnit.KM_S:
            return km_s()
