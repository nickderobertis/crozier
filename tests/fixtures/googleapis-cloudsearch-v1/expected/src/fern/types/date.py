

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Date(UniversalBaseModel):
    """
    Represents a whole calendar date, for example a date of birth. The time of day and time zone are either specified elsewhere or are not significant. The date is relative to the [Proleptic Gregorian Calendar](https://en.wikipedia.org/wiki/Proleptic_Gregorian_calendar). The date must be a valid calendar date between the year 1 and 9999.
    """

    day: typing.Optional[int] = pydantic.Field(default=None)
    """
    Day of month. Must be from 1 to 31 and valid for the year and month.
    """

    month: typing.Optional[int] = pydantic.Field(default=None)
    """
    Month of date. Must be from 1 to 12.
    """

    year: typing.Optional[int] = pydantic.Field(default=None)
    """
    Year of date. Must be from 1 to 9999.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
