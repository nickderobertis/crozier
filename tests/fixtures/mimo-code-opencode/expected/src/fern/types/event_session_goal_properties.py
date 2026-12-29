

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_session_goal_properties_goal import EventSessionGoalPropertiesGoal
from .event_session_goal_properties_last_verdict import EventSessionGoalPropertiesLastVerdict


class EventSessionGoalProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    goal: typing.Optional[EventSessionGoalPropertiesGoal] = None
    last_verdict: typing_extensions.Annotated[
        typing.Optional[EventSessionGoalPropertiesLastVerdict],
        FieldMetadata(alias="lastVerdict"),
        pydantic.Field(alias="lastVerdict"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
