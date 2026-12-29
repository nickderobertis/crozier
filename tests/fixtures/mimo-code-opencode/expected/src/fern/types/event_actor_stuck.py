

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_actor_stuck_properties import EventActorStuckProperties
from .event_actor_stuck_type import EventActorStuckType


class EventActorStuck(UniversalBaseModel):
    type: EventActorStuckType
    properties: EventActorStuckProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
