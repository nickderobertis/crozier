

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .coordinates import Coordinates
from .id import Id
from .location_id import LocationId


class Record(UniversalBaseModel):
    id: Id
    sensor_id: str
    gateway_id: typing.Optional[str] = None
    sensor_type: str
    timestamp: dt.datetime
    value: float
    unit: str
    lon_lat: typing.Optional[Coordinates] = None
    location_id: typing.Optional[LocationId] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    sequence: int
    received_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
