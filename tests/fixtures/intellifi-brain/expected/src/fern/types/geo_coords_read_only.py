

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .time_updated import TimeUpdated


class GeoCoordsReadOnly(UniversalBaseModel):
    """
    Last known geolocation estimate of this object. Not guaranteed to be included in response.
    """

    lat: typing.Optional[float] = pydantic.Field(default=None)
    """
    Latitude angle in degrees
    """

    lng: typing.Optional[float] = pydantic.Field(default=None)
    """
    Longitude angle in degrees
    """

    time_updated: typing.Optional[TimeUpdated] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
