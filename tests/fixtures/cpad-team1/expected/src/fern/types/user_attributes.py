

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserAttributes(UniversalBaseModel):
    first_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's first name
    """

    last_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's last name
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's email address
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's Password
    
    Password must contain at least one upper case, one lower case, one number and, one special character.
    """

    phone_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's phone number
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's country
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's country region/state
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's address
    """

    role_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's role identifier
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    User's account creation date
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    User's account last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
