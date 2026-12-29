

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_hook_react_reentered_properties_phase import EventHookReactReenteredPropertiesPhase


class EventHookReactReenteredProperties(UniversalBaseModel):
    phase: EventHookReactReenteredPropertiesPhase
    actor_id: typing_extensions.Annotated[str, FieldMetadata(alias="actorID"), pydantic.Field(alias="actorID")]
    agent_type: typing_extensions.Annotated[str, FieldMetadata(alias="agentType"), pydantic.Field(alias="agentType")]
    iteration: float
    triggered_by_plugins: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="triggeredByPlugins"), pydantic.Field(alias="triggeredByPlugins")
    ]
    reason_preview: typing_extensions.Annotated[
        str, FieldMetadata(alias="reasonPreview"), pydantic.Field(alias="reasonPreview")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
