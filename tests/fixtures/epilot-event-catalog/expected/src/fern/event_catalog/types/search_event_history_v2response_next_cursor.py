

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SearchEventHistoryV2ResponseNextCursor(UniversalBaseModel):
    """
    Cursor for pagination. Use this to get the next page of results.
    """

    event_time: typing.Optional[str] = pydantic.Field(default=None)
    """
    Timestamp from the last event in the current page
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Event ID from the last event in the current page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
