

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_message_part_delta_properties import EventMessagePartDeltaProperties
from .event_message_part_delta_type import EventMessagePartDeltaType


class EventMessagePartDelta(UniversalBaseModel):
    type: EventMessagePartDeltaType
    properties: EventMessagePartDeltaProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
