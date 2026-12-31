

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GateSession(UniversalBaseModel):
    """
    A gate session as the edge reads it. It carries no token.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The address the identity provider verified at sign-in; absent when it verified none.
    """

    expires_at: dt.datetime
    password: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True for the session of a visit a password opened, which names one app and no person. Absent for a person's session.
    """

    session_id: str = pydantic.Field()
    """
    32 bytes in hex.
    """

    sub: str = pydantic.Field()
    """
    The subject the identity provider signed in; empty for a session a password opened.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
