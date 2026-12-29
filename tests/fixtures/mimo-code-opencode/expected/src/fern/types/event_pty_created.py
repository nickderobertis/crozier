

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_pty_created_properties import EventPtyCreatedProperties
from .event_pty_created_type import EventPtyCreatedType


class EventPtyCreated(UniversalBaseModel):
    type: EventPtyCreatedType
    properties: EventPtyCreatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
