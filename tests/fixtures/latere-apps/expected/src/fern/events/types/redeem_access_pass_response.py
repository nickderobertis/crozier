

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RedeemAccessPassResponse(UniversalBaseModel):
    expires_at: dt.datetime = pydantic.Field()
    """
    When the gate session ends.
    """

    session: str = pydantic.Field()
    """
    The gate session, 32 bytes in hex.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
