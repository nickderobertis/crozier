

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleTypeLatLng(UniversalBaseModel):
    """
    An object that represents a latitude/longitude pair. This is expressed as a pair of doubles to represent degrees latitude and degrees longitude. Unless specified otherwise, this object must conform to the WGS84 standard. Values must be within normalized ranges.
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    The latitude in degrees. It must be in the range [-90.0, +90.0].
    """

    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    The longitude in degrees. It must be in the range [-180.0, +180.0].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
