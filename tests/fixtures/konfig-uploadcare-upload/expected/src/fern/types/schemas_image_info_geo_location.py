

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SchemasImageInfoGeoLocation(UniversalBaseModel):
    """
    Geo-location of image from EXIF.
    """

    latitude: float = pydantic.Field()
    """
    Location latitude.
    """

    longitude: float = pydantic.Field()
    """
    Location longitude.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
