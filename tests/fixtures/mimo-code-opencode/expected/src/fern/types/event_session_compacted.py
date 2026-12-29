

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_compacted_properties import EventSessionCompactedProperties
from .event_session_compacted_type import EventSessionCompactedType


class EventSessionCompacted(UniversalBaseModel):
    type: EventSessionCompactedType
    properties: EventSessionCompactedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
