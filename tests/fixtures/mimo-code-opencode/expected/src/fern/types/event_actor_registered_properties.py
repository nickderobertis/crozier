

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_actor_registered_properties_mode import EventActorRegisteredPropertiesMode


class EventActorRegisteredProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    actor_id: typing_extensions.Annotated[str, FieldMetadata(alias="actorID"), pydantic.Field(alias="actorID")]
    mode: EventActorRegisteredPropertiesMode
    parent_actor_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentActorID"), pydantic.Field(alias="parentActorID")
    ] = None
    description: str
    agent: str
    background: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
