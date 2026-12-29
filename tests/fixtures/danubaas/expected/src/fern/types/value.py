

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .coordinates import Coordinates
from .id import Id
from .location_id import LocationId
from .value_metadata import ValueMetadata


class Value(UniversalBaseModel):
    id: Id
    sensor_id: str
    gateway_id: typing.Optional[str] = None
    sensor_type: str
    timestamp: dt.datetime = pydantic.Field()
    """
    RFC3339 with timezone; years 1970–9999; at most microsecond precision
    """

    value: float = pydantic.Field()
    """
    Finite numeric observation; zero is valid
    """

    unit: str = pydantic.Field()
    """
    Maximum 32 UTF-8 bytes; no surrounding whitespace
    """

    lon_lat: typing.Optional[Coordinates] = None
    location_id: typing.Optional[LocationId] = None
    metadata: typing.Optional[ValueMetadata] = pydantic.Field(default=None)
    """
    Source-specific JSON fields; key length 1–128 UTF-8 bytes. If minimum or maximum is present, both must be finite numbers in the observation unit with minimum <= value <= maximum.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
