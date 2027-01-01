

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .role_relationships_permissions import RoleRelationshipsPermissions
from .role_relationships_users import RoleRelationshipsUsers


class RoleRelationships(UniversalBaseModel):
    """
    Related resources to this *Role* resource
    """

    users: typing.Optional[RoleRelationshipsUsers] = pydantic.Field(default=None)
    """
    Users own this role
    """

    permissions: typing.Optional[RoleRelationshipsPermissions] = pydantic.Field(default=None)
    """
    Role permissions
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
