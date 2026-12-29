

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_command_executed_properties import EventCommandExecutedProperties
from .event_command_executed_type import EventCommandExecutedType


class EventCommandExecuted(UniversalBaseModel):
    type: EventCommandExecutedType
    properties: EventCommandExecutedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
