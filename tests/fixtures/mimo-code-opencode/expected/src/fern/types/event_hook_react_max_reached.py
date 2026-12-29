

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_hook_react_max_reached_properties import EventHookReactMaxReachedProperties
from .event_hook_react_max_reached_type import EventHookReactMaxReachedType


class EventHookReactMaxReached(UniversalBaseModel):
    type: EventHookReactMaxReachedType
    properties: EventHookReactMaxReachedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
