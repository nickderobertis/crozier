

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_task_created_properties import EventTaskCreatedProperties
from .event_task_created_type import EventTaskCreatedType


class EventTaskCreated(UniversalBaseModel):
    type: EventTaskCreatedType
    properties: EventTaskCreatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
