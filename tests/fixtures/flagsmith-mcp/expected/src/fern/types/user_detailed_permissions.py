

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .derived_from import DerivedFrom
from .detailed_permissions import DetailedPermissions


class UserDetailedPermissions(UniversalBaseModel):
    admin: bool
    permissions: typing.List[DetailedPermissions]
    is_directly_granted: bool
    derived_from: DerivedFrom

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
