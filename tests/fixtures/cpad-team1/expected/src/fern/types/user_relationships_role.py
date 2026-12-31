

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_relationships_role_data import UserRelationshipsRoleData
from .user_relationships_role_links import UserRelationshipsRoleLinks


class UserRelationshipsRole(UniversalBaseModel):
    """
    User role info
    """

    links: UserRelationshipsRoleLinks
    data: typing.Optional[UserRelationshipsRoleData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
