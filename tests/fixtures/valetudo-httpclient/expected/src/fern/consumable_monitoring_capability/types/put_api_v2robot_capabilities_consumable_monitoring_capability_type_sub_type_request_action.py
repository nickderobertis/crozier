

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction(enum.StrEnum):
    RESET = "reset"

    def visit(self, reset: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction.RESET:
            return reset()
