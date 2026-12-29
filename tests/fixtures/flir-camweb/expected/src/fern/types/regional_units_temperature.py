

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RegionalUnitsTemperature(enum.StrEnum):
    CELSIUS = "celsius"
    FAHRENHEIT = "fahrenheit"

    def visit(self, celsius: typing.Callable[[], T_Result], fahrenheit: typing.Callable[[], T_Result]) -> T_Result:
        if self is RegionalUnitsTemperature.CELSIUS:
            return celsius()
        if self is RegionalUnitsTemperature.FAHRENHEIT:
            return fahrenheit()
