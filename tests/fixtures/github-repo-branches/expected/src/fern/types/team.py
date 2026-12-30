

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nullable_team_simple import NullableTeamSimple
from .team_permissions import TeamPermissions


class Team(UniversalBaseModel):
    """
    Groups of organization members that gives permissions on specified repositories.
    """

    id: int
    node_id: str
    name: str
    slug: str
    description: str
    privacy: typing.Optional[str] = None
    permission: str
    permissions: typing.Optional[TeamPermissions] = None
    url: str
    html_url: str
    members_url: str
    repositories_url: str
    parent: NullableTeamSimple

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
