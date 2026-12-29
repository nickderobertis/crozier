

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_management_model_user_management_action import UserManagementModelUserManagementAction


class UserManagementModel(UniversalBaseModel):
    user_management_action: typing.Optional[UserManagementModelUserManagementAction] = None
    username: typing.Optional[str] = None
    password: typing.Optional[str] = None
    groups: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
