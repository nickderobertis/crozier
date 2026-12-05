

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_rate_limits_updated_rate_limits_item import (
    RealtimeServerEventRateLimitsUpdatedRateLimitsItem,
)
from .realtime_server_event_rate_limits_updated_type import RealtimeServerEventRateLimitsUpdatedType


class RealtimeServerEventRateLimitsUpdated(UniversalBaseModel):
    """
    Emitted at the beginning of a Response to indicate the updated rate limits.
    When a Response is created some tokens will be "reserved" for the output
    tokens, the rate limits shown here reflect that reservation, which is then
    adjusted accordingly once the Response is completed.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventRateLimitsUpdatedType = pydantic.Field()
    """
    The event type, must be `rate_limits.updated`.
    """

    rate_limits: typing.List[RealtimeServerEventRateLimitsUpdatedRateLimitsItem] = pydantic.Field()
    """
    List of rate limit information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
