

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .url import Url


class ResponseEnvelope(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of items in the response (as set in the query or by default).
    """

    count_current: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of items available to return.
    """

    is_limited: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Becomes false when the number of results is smaller than limit.
    """

    next_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to the next page of items. ( null if none)
    """

    query_duration_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Amount of time, in milliseconds, the request needed to complete.
    """

    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
