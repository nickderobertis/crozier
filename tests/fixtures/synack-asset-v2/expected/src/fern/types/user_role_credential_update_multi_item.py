

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .user_role_credential_update import UserRoleCredentialUpdate
from .writable_uid import WritableUid


class UserRoleCredentialUpdateMultiItem(UserRoleCredentialUpdate):
    """
    Item in a bulk update to a credentials used by an application in context of a user role.
    """

    uid: WritableUid

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
