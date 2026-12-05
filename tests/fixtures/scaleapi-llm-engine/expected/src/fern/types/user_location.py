

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_location_type import UserLocationType
from .web_search_location import WebSearchLocation


class UserLocation(UniversalBaseModel):
    type: UserLocationType = pydantic.Field()
    """
    The type of location approximation. Always `approximate`.
    """

    approximate: WebSearchLocation

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
