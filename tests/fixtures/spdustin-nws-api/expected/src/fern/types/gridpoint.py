

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geometry_string import GeometryString
from .gridpoint_hazards import GridpointHazards
from .gridpoint_type import GridpointType
from .gridpoint_weather import GridpointWeather
from .iso8601interval_two import Iso8601IntervalTwo
from .json_ld_context import JsonLdContext
from .quantitative_value import QuantitativeValue


class Gridpoint(UniversalBaseModel):
    """
    Raw forecast data for a 2.5km grid square. This is a list of all potential data layers that may appear. Some layers may not be present in all areas. * temperature * dewpoint * maxTemperature * minTemperature * relativeHumidity * apparentTemperature * heatIndex * windChill * wetBulbGlobeTemperature * skyCover * windDirection * windSpeed * windGust * weather * hazards: Watch and advisory products in effect * probabilityOfPrecipitation * quantitativePrecipitation * iceAccumulation * snowfallAmount * snowLevel * ceilingHeight * visibility * transportWindSpeed * transportWindDirection * mixingHeight * hainesIndex * lightningActivityLevel * twentyFootWindSpeed * twentyFootWindDirection * waveHeight * wavePeriod * waveDirection * primarySwellHeight * primarySwellDirection * secondarySwellHeight * secondarySwellDirection * wavePeriod2 * windWaveHeight * dispersionIndex * pressure: Barometric pressure * probabilityOfTropicalStormWinds * probabilityOfHurricaneWinds * potentialOf15mphWinds * potentialOf25mphWinds * potentialOf35mphWinds * potentialOf45mphWinds * potentialOf20mphWindGusts * potentialOf30mphWindGusts * potentialOf40mphWindGusts * potentialOf50mphWindGusts * potentialOf60mphWindGusts * grasslandFireDangerIndex * probabilityOfThunder * davisStabilityIndex * atmosphericDispersionIndex * lowVisibilityOccurrenceRiskIndex * stability * redFlagThreatIndex
    """

    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    geometry: typing.Optional[GeometryString] = None
    id: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="@id"), pydantic.Field(alias="@id")] = (
        None
    )
    type: typing_extensions.Annotated[
        typing.Optional[GridpointType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    update_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updateTime"), pydantic.Field(alias="updateTime")
    ] = None
    valid_times: typing_extensions.Annotated[
        typing.Optional[Iso8601IntervalTwo], FieldMetadata(alias="validTimes"), pydantic.Field(alias="validTimes")
    ] = None
    elevation: typing.Optional[QuantitativeValue] = None
    forecast_office: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="forecastOffice"), pydantic.Field(alias="forecastOffice")
    ] = None
    grid_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gridId"), pydantic.Field(alias="gridId")
    ] = None
    grid_x: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gridX"), pydantic.Field(alias="gridX")
    ] = None
    grid_y: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="gridY"), pydantic.Field(alias="gridY")
    ] = None
    weather: typing.Optional[GridpointWeather] = None
    hazards: typing.Optional[GridpointHazards] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
