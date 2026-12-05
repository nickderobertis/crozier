

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointForecastUnits(enum.StrEnum):
    """
    Denotes the units used in the textual portions of the forecast.
    """

    US = "us"
    SI = "si"

    def visit(self, us: typing.Callable[[], T_Result], si: typing.Callable[[], T_Result]) -> T_Result:
        if self is GridpointForecastUnits.US:
            return us()
        if self is GridpointForecastUnits.SI:
            return si()
