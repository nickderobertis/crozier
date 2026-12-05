

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_object import UserObject
from .user_role import UserRole


class User(UniversalBaseModel):
    """
    Represents an individual `user` within an organization.
    """

    object: UserObject = pydantic.Field()
    """
    The object type, which is always `organization.user`
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints
    """

    name: str = pydantic.Field()
    """
    The name of the user
    """

    email: str = pydantic.Field()
    """
    The email address of the user
    """

    role: UserRole = pydantic.Field()
    """
    `owner` or `reader`
    """

    added_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of when the user was added.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
