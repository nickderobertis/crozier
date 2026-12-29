

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_actor_status_properties_last_outcome import EventActorStatusPropertiesLastOutcome
from .event_actor_status_properties_status import EventActorStatusPropertiesStatus


class EventActorStatusProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    actor_id: typing_extensions.Annotated[str, FieldMetadata(alias="actorID"), pydantic.Field(alias="actorID")]
    status: EventActorStatusPropertiesStatus
    last_outcome: typing_extensions.Annotated[
        typing.Optional[EventActorStatusPropertiesLastOutcome],
        FieldMetadata(alias="lastOutcome"),
        pydantic.Field(alias="lastOutcome"),
    ] = None
    turn_count: typing_extensions.Annotated[float, FieldMetadata(alias="turnCount"), pydantic.Field(alias="turnCount")]
    last_turn_time: typing_extensions.Annotated[
        float, FieldMetadata(alias="lastTurnTime"), pydantic.Field(alias="lastTurnTime")
    ]
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
