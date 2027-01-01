

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HistoryListIngameInner(UniversalBaseModel):
    user_uuid: typing.Optional[str] = pydantic.Field(default=None)
    """
    UUID of user.
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when user created feedback
    """

    credits: typing.Optional[int] = pydantic.Field(default=None)
    """
    No. of credits.
    """

    transaction_type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
