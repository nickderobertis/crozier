

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnOceanConfigurationRepeaterMode(enum.StrEnum):
    OFF = "off"
    ON = "on"
    SELECTIVE = "selective"

    def visit(
        self,
        off: typing.Callable[[], T_Result],
        on: typing.Callable[[], T_Result],
        selective: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnOceanConfigurationRepeaterMode.OFF:
            return off()
        if self is EnOceanConfigurationRepeaterMode.ON:
            return on()
        if self is EnOceanConfigurationRepeaterMode.SELECTIVE:
            return selective()
