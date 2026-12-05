

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geometry_string import GeometryString
from .json_ld_context import JsonLdContext
from .nws_forecast_office_id import NwsForecastOfficeId
from .nws_zone_id import NwsZoneId
from .nws_zone_type import NwsZoneType
from .zone_state import ZoneState
from .zone_type import ZoneType


class Zone(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    geometry: typing.Optional[GeometryString] = None
    id: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="@id"), pydantic.Field(alias="@id")] = (
        None
    )
    type: typing_extensions.Annotated[
        typing.Optional[ZoneType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    id: typing.Optional[NwsZoneId] = None
    type: typing.Optional[NwsZoneType] = None
    name: typing.Optional[str] = None
    effective_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="effectiveDate"), pydantic.Field(alias="effectiveDate")
    ] = None
    expiration_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="expirationDate"), pydantic.Field(alias="expirationDate")
    ] = None
    state: typing.Optional[ZoneState] = None
    forecast_office: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="forecastOffice"), pydantic.Field(alias="forecastOffice")
    ] = None
    grid_identifier: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gridIdentifier"), pydantic.Field(alias="gridIdentifier")
    ] = None
    awips_location_identifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="awipsLocationIdentifier"),
        pydantic.Field(alias="awipsLocationIdentifier"),
    ] = None
    cwa: typing.Optional[typing.List[NwsForecastOfficeId]] = None
    forecast_offices: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="forecastOffices"),
        pydantic.Field(alias="forecastOffices"),
    ] = None
    time_zone: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="timeZone"), pydantic.Field(alias="timeZone")
    ] = None
    observation_stations: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="observationStations"),
        pydantic.Field(alias="observationStations"),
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
