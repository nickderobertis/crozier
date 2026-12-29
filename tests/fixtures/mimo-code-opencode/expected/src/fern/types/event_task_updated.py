

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_task_updated_properties import EventTaskUpdatedProperties
from .event_task_updated_type import EventTaskUpdatedType


class EventTaskUpdated(UniversalBaseModel):
    type: EventTaskUpdatedType
    properties: EventTaskUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
