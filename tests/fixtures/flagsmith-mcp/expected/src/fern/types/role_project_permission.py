

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .permissions_tag_based_permission import PermissionsTagBasedPermission


class RoleProjectPermission(UniversalBaseModel):
    id: typing.Optional[int] = None
    role: typing.Optional[int] = None
    project: int
    permissions: typing.List[PermissionsTagBasedPermission]
    admin: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
