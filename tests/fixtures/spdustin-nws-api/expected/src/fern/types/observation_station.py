

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geometry_string import GeometryString
from .json_ld_context import JsonLdContext
from .observation_station_type import ObservationStationType
from .quantitative_value import QuantitativeValue


class ObservationStation(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    geometry: typing.Optional[GeometryString] = None
    id: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="@id"), pydantic.Field(alias="@id")] = (
        None
    )
    type: typing_extensions.Annotated[
        typing.Optional[ObservationStationType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    elevation: typing.Optional[QuantitativeValue] = None
    station_identifier: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stationIdentifier"), pydantic.Field(alias="stationIdentifier")
    ] = None
    name: typing.Optional[str] = None
    time_zone: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="timeZone"), pydantic.Field(alias="timeZone")
    ] = None
    forecast: typing.Optional[str] = pydantic.Field(default=None)
    """
    A link to the NWS public forecast zone containing this station.
    """

    county: typing.Optional[str] = pydantic.Field(default=None)
    """
    A link to the NWS county zone containing this station.
    """

    fire_weather_zone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fireWeatherZone"),
        pydantic.Field(
            alias="fireWeatherZone", description="A link to the NWS fire weather forecast zone containing this station."
        ),
    ] = None
    """
    A link to the NWS fire weather forecast zone containing this station.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
