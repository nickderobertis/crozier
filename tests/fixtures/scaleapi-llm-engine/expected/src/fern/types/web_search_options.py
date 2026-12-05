

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_location import UserLocation
from .web_search_context_size import WebSearchContextSize


class WebSearchOptions(UniversalBaseModel):
    user_location: typing.Optional[UserLocation] = pydantic.Field(default=None)
    """
    Approximate location parameters for the search.
    """

    search_context_size: typing.Optional[WebSearchContextSize] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
