

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoManualControlMovementCommandType(enum.StrEnum):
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
        if self is ValetudoManualControlMovementCommandType.FORWARD:
            return forward()
        if self is ValetudoManualControlMovementCommandType.BACKWARD:
            return backward()
        if self is ValetudoManualControlMovementCommandType.ROTATE_CLOCKWISE:
            return rotate_clockwise()
        if self is ValetudoManualControlMovementCommandType.ROTATE_COUNTERCLOCKWISE:
            return rotate_counterclockwise()
