

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .gridpoint_forecast_period_temperature import GridpointForecastPeriodTemperature
from .gridpoint_forecast_period_temperature_trend import GridpointForecastPeriodTemperatureTrend
from .gridpoint_forecast_period_temperature_unit import GridpointForecastPeriodTemperatureUnit
from .gridpoint_forecast_period_wind_direction import GridpointForecastPeriodWindDirection
from .gridpoint_forecast_period_wind_gust import GridpointForecastPeriodWindGust
from .gridpoint_forecast_period_wind_speed import GridpointForecastPeriodWindSpeed
from .quantitative_value import QuantitativeValue


class GridpointForecastPeriod(UniversalBaseModel):
    """
    An object containing forecast information for a specific time period (generally 12-hour or 1-hour).
    """

    number: typing.Optional[int] = pydantic.Field(default=None)
    """
    Sequential period number.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A textual identifier for the period. This value will not be present for hourly forecasts.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="The starting time that this forecast period is valid for."),
    ] = None
    """
    The starting time that this forecast period is valid for.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="The ending time that this forecast period is valid for."),
    ] = None
    """
    The ending time that this forecast period is valid for.
    """

    is_daytime: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDaytime"),
        pydantic.Field(alias="isDaytime", description="Indicates whether this period is daytime or nighttime."),
    ] = None
    """
    Indicates whether this period is daytime or nighttime.
    """

    temperature: typing.Optional[GridpointForecastPeriodTemperature] = pydantic.Field(default=None)
    """
    High/low temperature for the period, depending on whether the period is day or night. This property as an integer value is deprecated. Future versions will express this value as a quantitative value object. To make use of the future standard format now, set the "forecast_temperature_qv" feature flag on the request.
    """

    temperature_unit: typing_extensions.Annotated[
        typing.Optional[GridpointForecastPeriodTemperatureUnit],
        FieldMetadata(alias="temperatureUnit"),
        pydantic.Field(
            alias="temperatureUnit",
            description='The unit of the temperature value (Fahrenheit or Celsius). This property is deprecated. Future versions will indicate the unit within the quantitative value object for the temperature property. To make use of the future standard format now, set the "forecast_temperature_qv" feature flag on the request.',
        ),
    ] = None
    """
    The unit of the temperature value (Fahrenheit or Celsius). This property is deprecated. Future versions will indicate the unit within the quantitative value object for the temperature property. To make use of the future standard format now, set the "forecast_temperature_qv" feature flag on the request.
    """

    temperature_trend: typing_extensions.Annotated[
        typing.Optional[GridpointForecastPeriodTemperatureTrend],
        FieldMetadata(alias="temperatureTrend"),
        pydantic.Field(
            alias="temperatureTrend",
            description="If not null, indicates a non-diurnal temperature trend for the period (either rising temperature overnight, or falling temperature during the day)",
        ),
    ] = None
    """
    If not null, indicates a non-diurnal temperature trend for the period (either rising temperature overnight, or falling temperature during the day)
    """

    probability_of_precipitation: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="probabilityOfPrecipitation"),
        pydantic.Field(alias="probabilityOfPrecipitation"),
    ] = None
    dewpoint: typing.Optional[QuantitativeValue] = None
    relative_humidity: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="relativeHumidity"),
        pydantic.Field(alias="relativeHumidity"),
    ] = None
    wind_speed: typing_extensions.Annotated[
        typing.Optional[GridpointForecastPeriodWindSpeed],
        FieldMetadata(alias="windSpeed"),
        pydantic.Field(
            alias="windSpeed",
            description='Wind speed for the period. This property as an string value is deprecated. Future versions will express this value as a quantitative value object. To make use of the future standard format now, set the "forecast_wind_speed_qv" feature flag on the request.',
        ),
    ] = None
    """
    Wind speed for the period. This property as an string value is deprecated. Future versions will express this value as a quantitative value object. To make use of the future standard format now, set the "forecast_wind_speed_qv" feature flag on the request.
    """

    wind_gust: typing_extensions.Annotated[
        typing.Optional[GridpointForecastPeriodWindGust],
        FieldMetadata(alias="windGust"),
        pydantic.Field(
            alias="windGust",
            description='Peak wind gust for the period. This property as a string value is deprecated. Future versions will express this value as a quantitative value object. To make use of the future standard format now, set the "forecast_wind_speed_qv" feature flag on the request.',
        ),
    ] = None
    """
    Peak wind gust for the period. This property as a string value is deprecated. Future versions will express this value as a quantitative value object. To make use of the future standard format now, set the "forecast_wind_speed_qv" feature flag on the request.
    """

    wind_direction: typing_extensions.Annotated[
        typing.Optional[GridpointForecastPeriodWindDirection],
        FieldMetadata(alias="windDirection"),
        pydantic.Field(
            alias="windDirection",
            description="The prevailing direction of the wind for the period, using a 16-point compass.",
        ),
    ] = None
    """
    The prevailing direction of the wind for the period, using a 16-point compass.
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    A link to an icon representing the forecast summary.
    """

    short_forecast: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortForecast"),
        pydantic.Field(alias="shortForecast", description="A brief textual forecast summary for the period."),
    ] = None
    """
    A brief textual forecast summary for the period.
    """

    detailed_forecast: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="detailedForecast"),
        pydantic.Field(alias="detailedForecast", description="A detailed textual forecast for the period."),
    ] = None
    """
    A detailed textual forecast for the period.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
