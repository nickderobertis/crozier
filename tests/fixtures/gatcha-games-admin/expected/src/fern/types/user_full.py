

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .roles import Roles


class UserFull(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    UUID of user.
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user's username. Must be at least 5 characters long and contain only letters, numbers, and underscores.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user's email.
    """

    joindate: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when user created their account
    """

    currency: typing.Optional[int] = pydantic.Field(default=None)
    """
    In-game currency of the user.
    """

    pvp_score: typing.Optional[int] = pydantic.Field(default=None)
    """
    PvP score of the user.
    """

    role: typing.Optional[Roles] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
