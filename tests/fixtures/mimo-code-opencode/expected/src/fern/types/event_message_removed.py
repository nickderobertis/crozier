

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_message_removed_properties import EventMessageRemovedProperties
from .event_message_removed_type import EventMessageRemovedType


class EventMessageRemoved(UniversalBaseModel):
    type: EventMessageRemovedType
    properties: EventMessageRemovedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
