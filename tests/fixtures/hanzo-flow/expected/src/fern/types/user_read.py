

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserRead(UniversalBaseModel):
    id: typing.Optional[str] = None
    username: str
    profile_image: typing.Optional[str] = None
    store_api_key: typing.Optional[str] = None
    is_active: bool
    is_superuser: bool
    create_at: dt.datetime
    updated_at: dt.datetime
    last_login_at: typing.Optional[dt.datetime] = None
    optins: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
