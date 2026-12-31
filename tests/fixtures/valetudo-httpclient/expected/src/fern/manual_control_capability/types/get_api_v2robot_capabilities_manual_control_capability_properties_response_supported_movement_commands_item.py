

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem(enum.StrEnum):
    FORWARD = "forward"
    BACKWARD = "backward"
    ROTATE_CLOCKWISE = "rotate_clockwise"
    ROTATE_COUNTERCLOCKWISE = "rotate_counterclockwise"

    def visit(
        self,
        forward: typing.Callable[[], T_Result],
        backward: typing.Callable[[], T_Result],
        rotate_clockwise: typing.Callable[[], T_Result],
        rotate_counterclockwise: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem.FORWARD
        ):
            return forward()
        if (
            self
            is GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem.BACKWARD
        ):
            return backward()
        if (
            self
            is GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem.ROTATE_CLOCKWISE
        ):
            return rotate_clockwise()
        if (
            self
            is GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem.ROTATE_COUNTERCLOCKWISE
        ):
            return rotate_counterclockwise()
