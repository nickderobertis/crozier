

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Place(UniversalBaseModel):
    country: str = pydantic.Field()
    """
    An ISO 3166-1 alpha-2 country code.
    """

    place: str = pydantic.Field()
    """
    The place within the country.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
