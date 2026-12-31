

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event import Event
from .seek_pagination import SeekPagination


class EventPaginatedResult(UniversalBaseModel):
    """
    Paginated list of events.
    """

    pagination: typing.Optional[SeekPagination] = None
    models: typing.Optional[typing.List[Event]] = pydantic.Field(default=None)
    """
    Array of event objects.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
