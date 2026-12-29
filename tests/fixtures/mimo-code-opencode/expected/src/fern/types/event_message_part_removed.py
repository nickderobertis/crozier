

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_message_part_removed_properties import EventMessagePartRemovedProperties
from .event_message_part_removed_type import EventMessagePartRemovedType


class EventMessagePartRemoved(UniversalBaseModel):
    type: EventMessagePartRemovedType
    properties: EventMessagePartRemovedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
