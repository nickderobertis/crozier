

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .profile_retry_request_duration import ProfileRetryRequestDuration
from .retry_event import RetryEvent


class ProfileRetryRequest(UniversalBaseModel):
    on_events: typing.Optional[typing.List[RetryEvent]] = pydantic.Field(default=None)
    """
    The list of events that should be handled with retry. Supported events are `no-capacity`, `interruption`, `error`. Omit to retry on all events
    """

    duration: typing.Optional[ProfileRetryRequestDuration] = pydantic.Field(default=None)
    """
    The maximum period of retrying the run, e.g., `4h` or `1d`. The period is calculated as a run age for `no-capacity` event and as a time passed since the last `interruption` and `error` for `interruption` and `error` events.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
