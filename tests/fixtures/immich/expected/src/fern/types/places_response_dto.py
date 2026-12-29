

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PlacesResponseDto(UniversalBaseModel):
    admin1name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Administrative level 1 name (state/province)
    """

    admin2name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Administrative level 2 name (county/district)
    """

    latitude: float = pydantic.Field()
    """
    Latitude coordinate
    """

    longitude: float = pydantic.Field()
    """
    Longitude coordinate
    """

    name: str = pydantic.Field()
    """
    Place name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
