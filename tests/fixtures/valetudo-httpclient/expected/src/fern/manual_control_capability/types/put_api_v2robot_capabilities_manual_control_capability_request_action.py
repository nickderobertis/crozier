

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction(enum.StrEnum):
    ENABLE = "enable"
    DISABLE = "disable"
    MOVE = "move"

    def visit(
        self,
        enable: typing.Callable[[], T_Result],
        disable: typing.Callable[[], T_Result],
        move: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction.ENABLE:
            return enable()
        if self is PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction.DISABLE:
            return disable()
        if self is PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction.MOVE:
            return move()
