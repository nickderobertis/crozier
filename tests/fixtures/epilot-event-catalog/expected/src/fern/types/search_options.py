

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .search_options_cursor import SearchOptionsCursor
from .search_options_timestamp import SearchOptionsTimestamp


class SearchOptions(UniversalBaseModel):
    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of results to return
    """

    cursor: typing.Optional[SearchOptionsCursor] = pydantic.Field(default=None)
    """
    Cursor for pagination. Use the next_cursor from the previous response to get the next page.
    """

    timestamp: typing.Optional[SearchOptionsTimestamp] = pydantic.Field(default=None)
    """
    Filter events by timestamp range
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Filter by specific event ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
