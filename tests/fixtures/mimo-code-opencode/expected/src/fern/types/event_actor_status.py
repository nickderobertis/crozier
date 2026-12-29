

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_actor_status_properties import EventActorStatusProperties
from .event_actor_status_type import EventActorStatusType


class EventActorStatus(UniversalBaseModel):
    type: EventActorStatusType
    properties: EventActorStatusProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
