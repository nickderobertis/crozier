

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account import Account
from .current_account import CurrentAccount
from .project_role import ProjectRole
from .user_profile import UserProfile


class Me(UniversalBaseModel):
    accounts: typing.Optional[typing.List[Account]] = pydantic.Field(default=None)
    """
    List of Accounts this user can access
    """

    current_account: typing.Optional[CurrentAccount] = None
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the current User
    """

    profile: typing.Optional[UserProfile] = None
    project_roles: typing.Optional[typing.List[ProjectRole]] = pydantic.Field(default=None)
    """
    List of Project IDs in the current Account with the current User's role information
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
