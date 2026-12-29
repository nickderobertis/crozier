

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_team_created_properties import EventTeamCreatedProperties
from .event_team_created_type import EventTeamCreatedType


class EventTeamCreated(UniversalBaseModel):
    type: EventTeamCreatedType
    properties: EventTeamCreatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
