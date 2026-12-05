

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetActiveAlertsRequestRegionType(enum.StrEnum):
    LAND = "land"
    MARINE = "marine"

    def visit(self, land: typing.Callable[[], T_Result], marine: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetActiveAlertsRequestRegionType.LAND:
            return land()
        if self is GetActiveAlertsRequestRegionType.MARINE:
            return marine()
