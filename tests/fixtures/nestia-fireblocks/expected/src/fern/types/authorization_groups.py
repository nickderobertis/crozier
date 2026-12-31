

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorization_groups_users_value import AuthorizationGroupsUsersValue


class AuthorizationGroups(UniversalBaseModel):
    th: typing.Optional[float] = None
    users: typing.Optional[typing.Dict[str, AuthorizationGroupsUsersValue]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
