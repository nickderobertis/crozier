

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingsDisplayUnitsTemperature(enum.StrEnum):
    """
    Choice of unit for indication of temperatures.
    """

    CELSIUS = "Celsius"
    FAHRENHEIT = "Fahrenheit"
    KELVIN = "Kelvin"

    def visit(
        self,
        celsius: typing.Callable[[], T_Result],
        fahrenheit: typing.Callable[[], T_Result],
        kelvin: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettingsDisplayUnitsTemperature.CELSIUS:
            return celsius()
        if self is SettingsDisplayUnitsTemperature.FAHRENHEIT:
            return fahrenheit()
        if self is SettingsDisplayUnitsTemperature.KELVIN:
            return kelvin()
