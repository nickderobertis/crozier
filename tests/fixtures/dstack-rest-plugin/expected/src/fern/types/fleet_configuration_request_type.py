

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FleetConfigurationRequestType(enum.StrEnum):
    FLEET = "fleet"

    def visit(self, fleet: typing.Callable[[], T_Result]) -> T_Result:
        if self is FleetConfigurationRequestType.FLEET:
            return fleet()
