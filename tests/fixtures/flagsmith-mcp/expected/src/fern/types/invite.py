

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .role_enum import RoleEnum


class Invite(UniversalBaseModel):
    id: typing.Optional[int] = None
    email: str
    role: typing.Optional[RoleEnum] = None
    date_created: typing.Optional[dt.datetime] = None
    permission_groups: typing.Optional[typing.List[typing.Optional[int]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
