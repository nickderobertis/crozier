

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invite_role import InviteRole
from .invite_status import InviteStatus


class Invite(UniversalBaseModel):
    id: typing.Optional[float] = None
    email: typing.Optional[str] = None
    role: typing.Optional[InviteRole] = None
    status: typing.Optional[InviteStatus] = None
    valid_until: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Expiration timestamp for the invite
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
