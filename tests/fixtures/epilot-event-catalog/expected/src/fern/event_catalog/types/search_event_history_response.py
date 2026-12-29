

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.event import Event
from .search_event_history_response_next_cursor import SearchEventHistoryResponseNextCursor


class SearchEventHistoryResponse(UniversalBaseModel):
    results: typing.Optional[typing.List[Event]] = None
    next_cursor: typing.Optional[SearchEventHistoryResponseNextCursor] = pydantic.Field(default=None)
    """
    Cursor for pagination. Use this to get the next page of results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
