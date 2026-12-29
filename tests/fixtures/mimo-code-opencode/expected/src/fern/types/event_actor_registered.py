

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_actor_registered_properties import EventActorRegisteredProperties
from .event_actor_registered_type import EventActorRegisteredType


class EventActorRegistered(UniversalBaseModel):
    type: EventActorRegisteredType
    properties: EventActorRegisteredProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
