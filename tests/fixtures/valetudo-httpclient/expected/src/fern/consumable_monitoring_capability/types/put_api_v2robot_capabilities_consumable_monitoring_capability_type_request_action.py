

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeRequestAction(enum.StrEnum):
    RESET = "reset"

    def visit(self, reset: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeRequestAction.RESET:
            return reset()
