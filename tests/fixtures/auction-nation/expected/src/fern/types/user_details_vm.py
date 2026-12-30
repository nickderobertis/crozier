

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .role_dto import RoleDto
from .user_dto import UserDto


class UserDetailsVm(UniversalBaseModel):
    roles: typing.Optional[typing.List[RoleDto]] = None
    user: typing.Optional[UserDto] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
