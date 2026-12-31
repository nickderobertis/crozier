

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserPermissionGroupMembership(UniversalBaseModel):
    id: typing.Optional[int] = None
    email: str
    first_name: str
    last_name: str
    last_login: typing.Optional[dt.datetime] = None
    group_admin: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
