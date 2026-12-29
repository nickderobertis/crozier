

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_team_member_joined_properties import EventTeamMemberJoinedProperties
from .event_team_member_joined_type import EventTeamMemberJoinedType


class EventTeamMemberJoined(UniversalBaseModel):
    type: EventTeamMemberJoinedType
    properties: EventTeamMemberJoinedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
