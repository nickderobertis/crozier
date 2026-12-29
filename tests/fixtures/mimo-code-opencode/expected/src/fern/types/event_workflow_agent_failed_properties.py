

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_workflow_agent_failed_properties_reason import EventWorkflowAgentFailedPropertiesReason


class EventWorkflowAgentFailedProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    run_id: typing_extensions.Annotated[str, FieldMetadata(alias="runID"), pydantic.Field(alias="runID")]
    actor_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="actorID"), pydantic.Field(alias="actorID")
    ] = None
    agent_type: typing_extensions.Annotated[str, FieldMetadata(alias="agentType"), pydantic.Field(alias="agentType")]
    label: typing.Optional[str] = None
    phase: typing.Optional[str] = None
    reason: EventWorkflowAgentFailedPropertiesReason
    error_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="errorMessage"), pydantic.Field(alias="errorMessage")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
