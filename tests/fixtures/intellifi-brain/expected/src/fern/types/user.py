

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_read_only import IdReadOnly
from .time_created import TimeCreated
from .url import Url


class User(UniversalBaseModel):
    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address
    """

    first_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    First name
    """

    id: typing.Optional[IdReadOnly] = None
    is_admin: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not this is an administrator.
    """

    is_locked: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not this user is locked and can't change the password.
    """

    last_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last name
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    Password of the user
    """

    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeCreated] = None
    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
