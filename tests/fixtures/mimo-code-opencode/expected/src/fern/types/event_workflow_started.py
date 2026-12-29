

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_workflow_started_properties import EventWorkflowStartedProperties
from .event_workflow_started_type import EventWorkflowStartedType


class EventWorkflowStarted(UniversalBaseModel):
    type: EventWorkflowStartedType
    properties: EventWorkflowStartedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
