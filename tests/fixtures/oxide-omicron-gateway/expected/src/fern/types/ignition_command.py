

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IgnitionCommand(enum.StrEnum):
    """
    Ignition command.
    """

    POWER_ON = "power_on"
    POWER_OFF = "power_off"
    POWER_RESET = "power_reset"

    def visit(
        self,
        power_on: typing.Callable[[], T_Result],
        power_off: typing.Callable[[], T_Result],
        power_reset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IgnitionCommand.POWER_ON:
            return power_on()
        if self is IgnitionCommand.POWER_OFF:
            return power_off()
        if self is IgnitionCommand.POWER_RESET:
            return power_reset()
