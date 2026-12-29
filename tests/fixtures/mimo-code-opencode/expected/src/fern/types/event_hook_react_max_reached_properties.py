

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_hook_react_max_reached_properties_phase import EventHookReactMaxReachedPropertiesPhase


class EventHookReactMaxReachedProperties(UniversalBaseModel):
    phase: EventHookReactMaxReachedPropertiesPhase
    actor_id: typing_extensions.Annotated[str, FieldMetadata(alias="actorID"), pydantic.Field(alias="actorID")]
    agent_type: typing_extensions.Annotated[str, FieldMetadata(alias="agentType"), pydantic.Field(alias="agentType")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
