

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_retry_attempt_properties import EventSessionRetryAttemptProperties
from .event_session_retry_attempt_type import EventSessionRetryAttemptType


class EventSessionRetryAttempt(UniversalBaseModel):
    type: EventSessionRetryAttemptType
    properties: EventSessionRetryAttemptProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
