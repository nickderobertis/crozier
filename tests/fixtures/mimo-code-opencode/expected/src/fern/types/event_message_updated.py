

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_message_updated_properties import EventMessageUpdatedProperties
from .event_message_updated_type import EventMessageUpdatedType


class EventMessageUpdated(UniversalBaseModel):
    type: EventMessageUpdatedType
    properties: EventMessageUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
