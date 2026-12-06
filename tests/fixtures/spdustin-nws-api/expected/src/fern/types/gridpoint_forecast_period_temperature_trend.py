

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointForecastPeriodTemperatureTrend(enum.StrEnum):
    """
    If not null, indicates a non-diurnal temperature trend for the period (either rising temperature overnight, or falling temperature during the day)
    """

    RISING = "rising"
    FALLING = "falling"

    def visit(self, rising: typing.Callable[[], T_Result], falling: typing.Callable[[], T_Result]) -> T_Result:
        if self is GridpointForecastPeriodTemperatureTrend.RISING:
            return rising()
        if self is GridpointForecastPeriodTemperatureTrend.FALLING:
            return falling()
