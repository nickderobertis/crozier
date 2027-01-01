

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tag_based_permission import TagBasedPermission


class UserObjectPermissions(UniversalBaseModel):
    permissions: typing.List[str]
    admin: bool
    tag_based_permissions: typing.List[TagBasedPermission]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
