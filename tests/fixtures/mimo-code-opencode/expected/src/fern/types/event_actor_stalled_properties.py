

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventActorStalledProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    actor_id: typing_extensions.Annotated[str, FieldMetadata(alias="actorID"), pydantic.Field(alias="actorID")]
    description: str
    last_activity_time: typing_extensions.Annotated[
        float, FieldMetadata(alias="lastActivityTime"), pydantic.Field(alias="lastActivityTime")
    ]
    stalled_duration: typing_extensions.Annotated[
        float, FieldMetadata(alias="stalledDuration"), pydantic.Field(alias="stalledDuration")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
