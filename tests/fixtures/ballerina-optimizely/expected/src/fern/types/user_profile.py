

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserProfile(UniversalBaseModel):
    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's email
    """

    first_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's first name
    """

    last_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's last name
    """

    profile_image: typing.Optional[str] = pydantic.Field(default=None)
    """
    User's profile image URL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
