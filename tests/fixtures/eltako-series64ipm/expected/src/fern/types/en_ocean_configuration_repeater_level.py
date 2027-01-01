

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnOceanConfigurationRepeaterLevel(enum.StrEnum):
    OFF = "off"
    ONE_LEVEL = "oneLevel"
    TWO_LEVEL = "twoLevel"

    def visit(
        self,
        off: typing.Callable[[], T_Result],
        one_level: typing.Callable[[], T_Result],
        two_level: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnOceanConfigurationRepeaterLevel.OFF:
            return off()
        if self is EnOceanConfigurationRepeaterLevel.ONE_LEVEL:
            return one_level()
        if self is EnOceanConfigurationRepeaterLevel.TWO_LEVEL:
            return two_level()
