

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_rate_limits_updated_rate_limits_item_name import (
    RealtimeServerEventRateLimitsUpdatedRateLimitsItemName,
)


class RealtimeServerEventRateLimitsUpdatedRateLimitsItem(UniversalBaseModel):
    name: typing.Optional[RealtimeServerEventRateLimitsUpdatedRateLimitsItemName] = pydantic.Field(default=None)
    """
    The name of the rate limit (`requests`, `tokens`).
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum allowed value for the rate limit.
    """

    remaining: typing.Optional[int] = pydantic.Field(default=None)
    """
    The remaining value before the limit is reached.
    """

    reset_seconds: typing.Optional[float] = pydantic.Field(default=None)
    """
    Seconds until the rate limit resets.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
