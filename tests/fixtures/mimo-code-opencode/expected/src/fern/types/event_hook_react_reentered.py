

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_hook_react_reentered_properties import EventHookReactReenteredProperties
from .event_hook_react_reentered_type import EventHookReactReenteredType


class EventHookReactReentered(UniversalBaseModel):
    type: EventHookReactReenteredType
    properties: EventHookReactReenteredProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
