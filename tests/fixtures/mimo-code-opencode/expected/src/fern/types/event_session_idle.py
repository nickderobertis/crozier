

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_idle_properties import EventSessionIdleProperties
from .event_session_idle_type import EventSessionIdleType


class EventSessionIdle(UniversalBaseModel):
    type: EventSessionIdleType
    properties: EventSessionIdleProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
