

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AeGeoLocation(UniversalBaseModel):
    """
    Estimated latitude and longitude coordinates, in degrees. Contains one latitude and one longitude subfield.
    """

    latitude: str = pydantic.Field()
    """
    Latitude in degrees
    """

    longitude: str = pydantic.Field()
    """
    Longitude in degrees
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
