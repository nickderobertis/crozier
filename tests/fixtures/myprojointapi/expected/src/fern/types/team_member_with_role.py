

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .team_member_role import TeamMemberRole
from .user import User


class TeamMemberWithRole(UniversalBaseModel):
    id: typing.Optional[int] = None
    team_id: typing.Optional[int] = None
    user_id: typing.Optional[int] = None
    role_id: typing.Optional[int] = None
    tag_name: typing.Optional[str] = None
    tag_color: typing.Optional[str] = None
    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    Status of the team member
    """

    creator_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the user who added this member
    """

    user: typing.Optional[User] = None
    role: typing.Optional[TeamMemberRole] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
