

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserUpdate(UniversalBaseModel):
    username: typing.Optional[str] = None
    profile_image: typing.Optional[str] = None
    password: typing.Optional[str] = None
    is_active: typing.Optional[bool] = None
    is_superuser: typing.Optional[bool] = None
    last_login_at: typing.Optional[dt.datetime] = None
    optins: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
