

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_speed_proto_unit import GeostoreSpeedProtoUnit


class GeostoreSpeedProto(UniversalBaseModel):
    """
    A speed value and unit.
    """

    speed: typing.Optional[float] = pydantic.Field(default=None)
    """
    All speed values are stored in kilometers per hour.
    """

    unit: typing.Optional[GeostoreSpeedProtoUnit] = pydantic.Field(default=None)
    """
    Mapfacts only allows unit to be KILOMETERS_PER_HOUR.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
