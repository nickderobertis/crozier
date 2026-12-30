

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Profile(UniversalBaseModel):
    id: str
    username: str
    display_name: typing.Optional[str] = None
    about_me: typing.Optional[str] = None
    avatar: typing.Optional[str] = None
    bio: typing.Optional[str] = None
    timezone: typing.Optional[str] = None
    pronouns: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
