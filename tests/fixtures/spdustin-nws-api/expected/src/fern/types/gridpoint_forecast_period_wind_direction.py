

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointForecastPeriodWindDirection(enum.StrEnum):
    """
    The prevailing direction of the wind for the period, using a 16-point compass.
    """

    N = "N"
    NNE = "NNE"
    NE = "NE"
    ENE = "ENE"
    E = "E"
    ESE = "ESE"
    SE = "SE"
    SSE = "SSE"
    S = "S"
    SSW = "SSW"
    SW = "SW"
    WSW = "WSW"
    W = "W"
    WNW = "WNW"
    NW = "NW"
    NNW = "NNW"

    def visit(
        self,
        n: typing.Callable[[], T_Result],
        nne: typing.Callable[[], T_Result],
        ne: typing.Callable[[], T_Result],
        ene: typing.Callable[[], T_Result],
        e: typing.Callable[[], T_Result],
        ese: typing.Callable[[], T_Result],
        se: typing.Callable[[], T_Result],
        sse: typing.Callable[[], T_Result],
        s: typing.Callable[[], T_Result],
        ssw: typing.Callable[[], T_Result],
        sw: typing.Callable[[], T_Result],
        wsw: typing.Callable[[], T_Result],
        w: typing.Callable[[], T_Result],
        wnw: typing.Callable[[], T_Result],
        nw: typing.Callable[[], T_Result],
        nnw: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GridpointForecastPeriodWindDirection.N:
            return n()
        if self is GridpointForecastPeriodWindDirection.NNE:
            return nne()
        if self is GridpointForecastPeriodWindDirection.NE:
            return ne()
        if self is GridpointForecastPeriodWindDirection.ENE:
            return ene()
        if self is GridpointForecastPeriodWindDirection.E:
            return e()
        if self is GridpointForecastPeriodWindDirection.ESE:
            return ese()
        if self is GridpointForecastPeriodWindDirection.SE:
            return se()
        if self is GridpointForecastPeriodWindDirection.SSE:
            return sse()
        if self is GridpointForecastPeriodWindDirection.S:
            return s()
        if self is GridpointForecastPeriodWindDirection.SSW:
            return ssw()
        if self is GridpointForecastPeriodWindDirection.SW:
            return sw()
        if self is GridpointForecastPeriodWindDirection.WSW:
            return wsw()
        if self is GridpointForecastPeriodWindDirection.W:
            return w()
        if self is GridpointForecastPeriodWindDirection.WNW:
            return wnw()
        if self is GridpointForecastPeriodWindDirection.NW:
            return nw()
        if self is GridpointForecastPeriodWindDirection.NNW:
            return nnw()
