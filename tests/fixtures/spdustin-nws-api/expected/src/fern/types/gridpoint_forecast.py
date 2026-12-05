

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geometry_string import GeometryString
from .gridpoint_forecast_period import GridpointForecastPeriod
from .gridpoint_forecast_units import GridpointForecastUnits
from .iso8601interval_two import Iso8601IntervalTwo
from .json_ld_context import JsonLdContext
from .quantitative_value import QuantitativeValue


class GridpointForecast(UniversalBaseModel):
    """
    A multi-day forecast for a 2.5km grid square.
    """

    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    geometry: typing.Optional[GeometryString] = None
    units: typing.Optional[GridpointForecastUnits] = None
    forecast_generator: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="forecastGenerator"),
        pydantic.Field(
            alias="forecastGenerator",
            description="The internal generator class used to create the forecast text (used for NWS debugging).",
        ),
    ] = None
    """
    The internal generator class used to create the forecast text (used for NWS debugging).
    """

    generated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="generatedAt"),
        pydantic.Field(alias="generatedAt", description="The time this forecast data was generated."),
    ] = None
    """
    The time this forecast data was generated.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(
            alias="updateTime", description="The last update time of the data this forecast was generated from."
        ),
    ] = None
    """
    The last update time of the data this forecast was generated from.
    """

    valid_times: typing_extensions.Annotated[
        typing.Optional[Iso8601IntervalTwo], FieldMetadata(alias="validTimes"), pydantic.Field(alias="validTimes")
    ] = None
    elevation: typing.Optional[QuantitativeValue] = None
    periods: typing.Optional[typing.List[GridpointForecastPeriod]] = pydantic.Field(default=None)
    """
    An array of forecast periods.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
