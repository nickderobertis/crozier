

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ForecastItemDay(UniversalBaseModel):
    date: dt.date = pydantic.Field()
    """
    The day, in the zone.
    """

    expected: int = pydantic.Field()
    """
    How many runs are expected the rest of that day.
    """

    expected_skipped: int = pydantic.Field()
    """
    How many of those would be skipped.
    """

    ran: int = pydantic.Field()
    """
    How many of its runs worked that day.
    """

    skipped: int = pydantic.Field()
    """
    How many of its runs were skipped that day, by its allowance or the pool.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
