

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config import Config as types_config_Config
from .config_request import ConfigRequest
from .geo_coords import GeoCoords
from .id_read_only import IdReadOnly
from .is_online import IsOnline
from .request_counter import RequestCounter
from .senses import Senses
from .senses_request import SensesRequest
from .serial_number import SerialNumber
from .spot_base_antenna_report_locations_item import SpotBaseAntennaReportLocationsItem
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url


class SpotBase(UniversalBaseModel):
    antenna_report_locations: typing.Optional[typing.List[SpotBaseAntennaReportLocationsItem]] = pydantic.Field(
        default=None
    )
    """
    You may configure this field to an object which couples individual antenna ports to locations.
    """

    config: typing.Optional[types_config_Config] = None
    config_request: typing.Optional[ConfigRequest] = None
    geo_coords: typing.Optional[GeoCoords] = None
    id: typing.Optional[IdReadOnly] = None
    is_online: typing.Optional[IsOnline] = None
    request_counter: typing.Optional[RequestCounter] = None
    senses: typing.Optional[Senses] = None
    senses_request: typing.Optional[SensesRequest] = None
    serial_number: typing.Optional[SerialNumber] = None
    status: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    An object with specific information about the spot, directly send by the spot itself when the connection is created.
    """

    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None
    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
