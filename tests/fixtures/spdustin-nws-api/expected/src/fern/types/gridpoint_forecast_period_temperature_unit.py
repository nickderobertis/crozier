

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointForecastPeriodTemperatureUnit(enum.StrEnum):
    """
    The unit of the temperature value (Fahrenheit or Celsius). This property is deprecated. Future versions will indicate the unit within the quantitative value object for the temperature property. To make use of the future standard format now, set the "forecast_temperature_qv" feature flag on the request.
    """

    F = "F"
    C = "C"

    def visit(self, f: typing.Callable[[], T_Result], c: typing.Callable[[], T_Result]) -> T_Result:
        if self is GridpointForecastPeriodTemperatureUnit.F:
            return f()
        if self is GridpointForecastPeriodTemperatureUnit.C:
            return c()
