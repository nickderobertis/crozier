

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geometry_string import GeometryString
from .json_ld_context import JsonLdContext
from .nws_forecast_office_id import NwsForecastOfficeId
from .point_relative_location import PointRelativeLocation
from .point_type import PointType


class Point(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    geometry: typing.Optional[GeometryString] = None
    id: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="@id"), pydantic.Field(alias="@id")] = (
        None
    )
    type: typing_extensions.Annotated[
        typing.Optional[PointType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    cwa: typing.Optional[NwsForecastOfficeId] = None
    forecast_office: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="forecastOffice"), pydantic.Field(alias="forecastOffice")
    ] = None
    grid_id: typing_extensions.Annotated[
        typing.Optional[NwsForecastOfficeId], FieldMetadata(alias="gridId"), pydantic.Field(alias="gridId")
    ] = None
    grid_x: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gridX"), pydantic.Field(alias="gridX")
    ] = None
    grid_y: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gridY"), pydantic.Field(alias="gridY")
    ] = None
    forecast: typing.Optional[str] = None
    forecast_hourly: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="forecastHourly"), pydantic.Field(alias="forecastHourly")
    ] = None
    forecast_grid_data: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="forecastGridData"), pydantic.Field(alias="forecastGridData")
    ] = None
    observation_stations: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="observationStations"), pydantic.Field(alias="observationStations")
    ] = None
    relative_location: typing_extensions.Annotated[
        typing.Optional[PointRelativeLocation],
        FieldMetadata(alias="relativeLocation"),
        pydantic.Field(alias="relativeLocation"),
    ] = None
    forecast_zone: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="forecastZone"), pydantic.Field(alias="forecastZone")
    ] = None
    county: typing.Optional[str] = None
    fire_weather_zone: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fireWeatherZone"), pydantic.Field(alias="fireWeatherZone")
    ] = None
    time_zone: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="timeZone"), pydantic.Field(alias="timeZone")
    ] = None
    radar_station: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="radarStation"), pydantic.Field(alias="radarStation")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
