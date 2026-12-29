

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_inbox_arrived_properties import EventInboxArrivedProperties
from .event_inbox_arrived_type import EventInboxArrivedType


class EventInboxArrived(UniversalBaseModel):
    type: EventInboxArrivedType
    properties: EventInboxArrivedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
