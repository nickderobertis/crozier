

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SocialGraphApiProtoSearchProfileLocationInfo(UniversalBaseModel):
    lat: typing.Optional[float] = pydantic.Field(default=None)
    """
    Degrees [-90 .. 90]
    """

    lon: typing.Optional[float] = pydantic.Field(default=None)
    """
    Degrees [-180 .. 180]
    """

    radius: typing.Optional[float] = pydantic.Field(default=None)
    """
    Meters
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
