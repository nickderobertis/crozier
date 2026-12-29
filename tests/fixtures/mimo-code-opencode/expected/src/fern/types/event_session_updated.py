

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_updated_properties import EventSessionUpdatedProperties
from .event_session_updated_type import EventSessionUpdatedType


class EventSessionUpdated(UniversalBaseModel):
    type: EventSessionUpdatedType
    properties: EventSessionUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
