

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_deleted_properties import EventSessionDeletedProperties
from .event_session_deleted_type import EventSessionDeletedType


class EventSessionDeleted(UniversalBaseModel):
    type: EventSessionDeletedType
    properties: EventSessionDeletedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
