

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MapReverseGeocodeResponseDto(UniversalBaseModel):
    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City name
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country name
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    State/Province name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
