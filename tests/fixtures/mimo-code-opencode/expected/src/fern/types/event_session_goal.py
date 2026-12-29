

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_goal_properties import EventSessionGoalProperties
from .event_session_goal_type import EventSessionGoalType


class EventSessionGoal(UniversalBaseModel):
    type: EventSessionGoalType
    properties: EventSessionGoalProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
