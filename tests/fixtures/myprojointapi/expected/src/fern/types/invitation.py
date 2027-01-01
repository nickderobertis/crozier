

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .team_member_with_team import TeamMemberWithTeam


class Invitation(UniversalBaseModel):
    id: typing.Optional[int] = None
    user_id: typing.Optional[int] = None
    team_member_id: typing.Optional[int] = None
    team_member: typing_extensions.Annotated[
        typing.Optional[TeamMemberWithTeam], FieldMetadata(alias="teamMember"), pydantic.Field(alias="teamMember")
    ] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
