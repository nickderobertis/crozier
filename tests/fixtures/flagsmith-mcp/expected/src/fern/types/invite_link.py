

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .role_enum import RoleEnum


class InviteLink(UniversalBaseModel):
    id: typing.Optional[int] = None
    hash: typing.Optional[str] = None
    date_created: typing.Optional[dt.datetime] = None
    role: typing.Optional[RoleEnum] = None
    expires_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Datetime that the invite link will cease to be active. Leave blank to enable indefinitely.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
