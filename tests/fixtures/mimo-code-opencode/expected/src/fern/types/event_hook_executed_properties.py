

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_hook_executed_properties_event import EventHookExecutedPropertiesEvent
from .event_hook_executed_properties_outcome import EventHookExecutedPropertiesOutcome


class EventHookExecutedProperties(UniversalBaseModel):
    event: EventHookExecutedPropertiesEvent
    hook_id: typing_extensions.Annotated[str, FieldMetadata(alias="hookID"), pydantic.Field(alias="hookID")]
    plugin_name: typing_extensions.Annotated[str, FieldMetadata(alias="pluginName"), pydantic.Field(alias="pluginName")]
    actor_id: typing_extensions.Annotated[str, FieldMetadata(alias="actorID"), pydantic.Field(alias="actorID")]
    agent_type: typing_extensions.Annotated[str, FieldMetadata(alias="agentType"), pydantic.Field(alias="agentType")]
    duration_ms: typing_extensions.Annotated[
        float, FieldMetadata(alias="durationMs"), pydantic.Field(alias="durationMs")
    ]
    outcome: EventHookExecutedPropertiesOutcome
    continue_requested: typing_extensions.Annotated[
        bool, FieldMetadata(alias="continueRequested"), pydantic.Field(alias="continueRequested")
    ]
    reason_length: typing_extensions.Annotated[
        float, FieldMetadata(alias="reasonLength"), pydantic.Field(alias="reasonLength")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
