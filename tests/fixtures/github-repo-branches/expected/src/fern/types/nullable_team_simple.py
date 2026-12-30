

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NullableTeamSimple(UniversalBaseModel):
    """
    Groups of organization members that gives permissions on specified repositories.
    """

    id: int = pydantic.Field()
    """
    Unique identifier of the team
    """

    node_id: str
    url: str = pydantic.Field()
    """
    URL for the team
    """

    members_url: str
    name: str = pydantic.Field()
    """
    Name of the team
    """

    description: str = pydantic.Field()
    """
    Description of the team
    """

    permission: str = pydantic.Field()
    """
    Permission that the team will have for its repositories
    """

    privacy: typing.Optional[str] = pydantic.Field(default=None)
    """
    The level of privacy this team should have
    """

    html_url: str
    repositories_url: str
    slug: str
    ldap_dn: typing.Optional[str] = pydantic.Field(default=None)
    """
    Distinguished Name (DN) that team maps to within LDAP environment
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
