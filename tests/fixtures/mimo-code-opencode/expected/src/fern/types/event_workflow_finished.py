

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_workflow_finished_properties import EventWorkflowFinishedProperties
from .event_workflow_finished_type import EventWorkflowFinishedType


class EventWorkflowFinished(UniversalBaseModel):
    type: EventWorkflowFinishedType
    properties: EventWorkflowFinishedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
