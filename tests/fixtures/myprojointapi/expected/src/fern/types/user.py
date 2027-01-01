

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_gender import UserGender


class User(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    lastname: typing.Optional[str] = None
    gender: typing.Optional[UserGender] = None
    username: typing.Optional[str] = None
    email: typing.Optional[str] = None
    birthdate: typing.Optional[dt.date] = None
    lastvisit: typing.Optional[dt.datetime] = None
    avatar: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
