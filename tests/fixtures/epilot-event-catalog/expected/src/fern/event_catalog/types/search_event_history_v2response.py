

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.event_summary import EventSummary
from .search_event_history_v2response_next_cursor import SearchEventHistoryV2ResponseNextCursor


class SearchEventHistoryV2Response(UniversalBaseModel):
    results: typing.Optional[typing.List[EventSummary]] = None
    next_cursor: typing.Optional[SearchEventHistoryV2ResponseNextCursor] = pydantic.Field(default=None)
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
