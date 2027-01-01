

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_permission_group import UserPermissionGroup


class ListUserPermissionGroupProjectPermission(UniversalBaseModel):
    id: typing.Optional[int] = None
    permissions: typing.Optional[typing.List[str]] = None
    admin: typing.Optional[bool] = None
    group: UserPermissionGroup

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
