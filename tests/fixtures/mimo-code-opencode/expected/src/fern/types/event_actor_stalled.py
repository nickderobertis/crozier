

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_actor_stalled_properties import EventActorStalledProperties
from .event_actor_stalled_type import EventActorStalledType


class EventActorStalled(UniversalBaseModel):
    type: EventActorStalledType
    properties: EventActorStalledProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
