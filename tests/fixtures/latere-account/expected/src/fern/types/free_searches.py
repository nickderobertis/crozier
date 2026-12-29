

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FreeSearches(UniversalBaseModel):
    """
    No longer answered. Every web search is charged to the wallet, on every level, Quick included.
    """

    bound: int = pydantic.Field()
    """
    The free web searches one person makes on Quick in a UTC day.
    """

    resets_at: dt.datetime = pydantic.Field()
    """
    When the count resets, the next 00:00 UTC.
    """

    used: int = pydantic.Field()
    """
    The free web searches the caller made today.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
