

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class User(UniversalBaseModel):
    display_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name of the user, most commonly the Optimizely user's email.
    """

    email: str = pydantic.Field()
    """
    Email of the user.
    """

    first_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    First name of the user.
    """

    id: str = pydantic.Field()
    """
    ID of the user.
    """

    last_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last name of the user.
    """

    profile_image_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to the user profile image.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
