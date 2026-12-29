

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_workflow_agent_failed_properties import EventWorkflowAgentFailedProperties
from .event_workflow_agent_failed_type import EventWorkflowAgentFailedType


class EventWorkflowAgentFailed(UniversalBaseModel):
    type: EventWorkflowAgentFailedType
    properties: EventWorkflowAgentFailedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
