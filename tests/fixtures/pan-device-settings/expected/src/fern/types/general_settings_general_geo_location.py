

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GeneralSettingsGeneralGeoLocation(UniversalBaseModel):
    """
    Geographic coordinates
    """

    latitude: typing.Optional[str] = pydantic.Field(default=None)
    """
    Latitude
    """

    longitude: typing.Optional[str] = pydantic.Field(default=None)
    """
    Longitude
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
