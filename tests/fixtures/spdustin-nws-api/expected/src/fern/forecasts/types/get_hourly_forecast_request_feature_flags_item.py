

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetHourlyForecastRequestFeatureFlagsItem(enum.StrEnum):
    FORECAST_TEMPERATURE_QV = "forecast_temperature_qv"
    FORECAST_WIND_SPEED_QV = "forecast_wind_speed_qv"

    def visit(
        self,
        forecast_temperature_qv: typing.Callable[[], T_Result],
        forecast_wind_speed_qv: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetHourlyForecastRequestFeatureFlagsItem.FORECAST_TEMPERATURE_QV:
            return forecast_temperature_qv()
        if self is GetHourlyForecastRequestFeatureFlagsItem.FORECAST_WIND_SPEED_QV:
            return forecast_wind_speed_qv()
