

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventActorStuckProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    actor_id: typing_extensions.Annotated[str, FieldMetadata(alias="actorID"), pydantic.Field(alias="actorID")]
    description: str
    last_turn_time: typing_extensions.Annotated[
        float, FieldMetadata(alias="lastTurnTime"), pydantic.Field(alias="lastTurnTime")
    ]
    stuck_duration: typing_extensions.Annotated[
        float, FieldMetadata(alias="stuckDuration"), pydantic.Field(alias="stuckDuration")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
