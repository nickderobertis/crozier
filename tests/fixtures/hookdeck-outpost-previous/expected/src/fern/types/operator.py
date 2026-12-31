

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Operator(UniversalBaseModel):
    """
    Comparison operators for filtering by date-time values (RFC3339 or YYYY-MM-DD format).
    """

    gte: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Filter with value >= the specified date-time.
    """

    lte: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Filter with value <= the specified date-time.
    """

    gt: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Filter with value > the specified date-time.
    """

    lt: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Filter with value < the specified date-time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
