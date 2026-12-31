

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .role_relationships_users_links import RoleRelationshipsUsersLinks


class RoleRelationshipsUsers(UniversalBaseModel):
    """
    Users own this role
    """

    links: typing.Optional[RoleRelationshipsUsersLinks] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
