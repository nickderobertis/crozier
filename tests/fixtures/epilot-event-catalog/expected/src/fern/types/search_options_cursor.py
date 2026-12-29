

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SearchOptionsCursor(UniversalBaseModel):
    """
    Cursor for pagination. Use the next_cursor from the previous response to get the next page.
    """

    event_time: typing.Optional[str] = pydantic.Field(default=None)
    """
    Timestamp from the last event in the previous page
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Event ID from the last event in the previous page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
