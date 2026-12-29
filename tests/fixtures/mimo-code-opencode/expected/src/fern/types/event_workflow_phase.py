

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_workflow_phase_properties import EventWorkflowPhaseProperties
from .event_workflow_phase_type import EventWorkflowPhaseType


class EventWorkflowPhase(UniversalBaseModel):
    type: EventWorkflowPhaseType
    properties: EventWorkflowPhaseProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
