

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InspectionConstellationStatus(enum.StrEnum):
    OK = "ok"
    UNAVAILABLE = "unavailable"
    INVALID = "invalid"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InspectionConstellationStatus.OK:
            return ok()
        if self is InspectionConstellationStatus.UNAVAILABLE:
            return unavailable()
        if self is InspectionConstellationStatus.INVALID:
            return invalid()
