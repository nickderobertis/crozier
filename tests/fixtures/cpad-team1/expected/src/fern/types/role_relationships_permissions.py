

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .role_relationships_permissions_links import RoleRelationshipsPermissionsLinks


class RoleRelationshipsPermissions(UniversalBaseModel):
    """
    Role permissions
    """

    links: typing.Optional[RoleRelationshipsPermissionsLinks] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
