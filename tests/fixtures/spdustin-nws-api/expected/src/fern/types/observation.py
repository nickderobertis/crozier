

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geometry_string import GeometryString
from .json_ld_context import JsonLdContext
from .metar_phenomenon import MetarPhenomenon
from .observation_cloud_layers_item import ObservationCloudLayersItem
from .observation_type import ObservationType
from .quantitative_value import QuantitativeValue


class Observation(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    geometry: typing.Optional[GeometryString] = None
    id: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="@id"), pydantic.Field(alias="@id")] = (
        None
    )
    type: typing_extensions.Annotated[
        typing.Optional[ObservationType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    elevation: typing.Optional[QuantitativeValue] = None
    station: typing.Optional[str] = None
    timestamp: typing.Optional[dt.datetime] = None
    raw_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rawMessage"), pydantic.Field(alias="rawMessage")
    ] = None
    text_description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="textDescription"), pydantic.Field(alias="textDescription")
    ] = None
    icon: typing.Optional[str] = None
    present_weather: typing_extensions.Annotated[
        typing.Optional[typing.List[MetarPhenomenon]],
        FieldMetadata(alias="presentWeather"),
        pydantic.Field(alias="presentWeather"),
    ] = None
    temperature: typing.Optional[QuantitativeValue] = None
    dewpoint: typing.Optional[QuantitativeValue] = None
    wind_direction: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue], FieldMetadata(alias="windDirection"), pydantic.Field(alias="windDirection")
    ] = None
    wind_speed: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue], FieldMetadata(alias="windSpeed"), pydantic.Field(alias="windSpeed")
    ] = None
    wind_gust: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue], FieldMetadata(alias="windGust"), pydantic.Field(alias="windGust")
    ] = None
    barometric_pressure: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="barometricPressure"),
        pydantic.Field(alias="barometricPressure"),
    ] = None
    sea_level_pressure: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="seaLevelPressure"),
        pydantic.Field(alias="seaLevelPressure"),
    ] = None
    visibility: typing.Optional[QuantitativeValue] = None
    max_temperature_last24hours: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="maxTemperatureLast24Hours"),
        pydantic.Field(alias="maxTemperatureLast24Hours"),
    ] = None
    min_temperature_last24hours: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="minTemperatureLast24Hours"),
        pydantic.Field(alias="minTemperatureLast24Hours"),
    ] = None
    precipitation_last_hour: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="precipitationLastHour"),
        pydantic.Field(alias="precipitationLastHour"),
    ] = None
    precipitation_last3hours: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="precipitationLast3Hours"),
        pydantic.Field(alias="precipitationLast3Hours"),
    ] = None
    precipitation_last6hours: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="precipitationLast6Hours"),
        pydantic.Field(alias="precipitationLast6Hours"),
    ] = None
    relative_humidity: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue],
        FieldMetadata(alias="relativeHumidity"),
        pydantic.Field(alias="relativeHumidity"),
    ] = None
    wind_chill: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue], FieldMetadata(alias="windChill"), pydantic.Field(alias="windChill")
    ] = None
    heat_index: typing_extensions.Annotated[
        typing.Optional[QuantitativeValue], FieldMetadata(alias="heatIndex"), pydantic.Field(alias="heatIndex")
    ] = None
    cloud_layers: typing_extensions.Annotated[
        typing.Optional[typing.List[ObservationCloudLayersItem]],
        FieldMetadata(alias="cloudLayers"),
        pydantic.Field(alias="cloudLayers"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
