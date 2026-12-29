

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_hook_executed_properties import EventHookExecutedProperties
from .event_hook_executed_type import EventHookExecutedType


class EventHookExecuted(UniversalBaseModel):
    type: EventHookExecutedType
    properties: EventHookExecutedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
