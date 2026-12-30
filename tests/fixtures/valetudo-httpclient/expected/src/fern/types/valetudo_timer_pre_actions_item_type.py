

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoTimerPreActionsItemType(enum.StrEnum):
    FAN_SPEED_CONTROL = "fan_speed_control"
    WATER_USAGE_CONTROL = "water_usage_control"
    OPERATION_MODE_CONTROL = "operation_mode_control"

    def visit(
        self,
        fan_speed_control: typing.Callable[[], T_Result],
        water_usage_control: typing.Callable[[], T_Result],
        operation_mode_control: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValetudoTimerPreActionsItemType.FAN_SPEED_CONTROL:
            return fan_speed_control()
        if self is ValetudoTimerPreActionsItemType.WATER_USAGE_CONTROL:
            return water_usage_control()
        if self is ValetudoTimerPreActionsItemType.OPERATION_MODE_CONTROL:
            return operation_mode_control()
