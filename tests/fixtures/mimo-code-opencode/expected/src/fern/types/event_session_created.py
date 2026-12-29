

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_created_properties import EventSessionCreatedProperties
from .event_session_created_type import EventSessionCreatedType


class EventSessionCreated(UniversalBaseModel):
    type: EventSessionCreatedType
    properties: EventSessionCreatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
