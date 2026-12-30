

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleTypeTimeOfDay(UniversalBaseModel):
    """
    Represents a time of day. The date and time zone are either not significant or are specified elsewhere. An API may choose to allow leap seconds. Related types are google.type.Date and `google.protobuf.Timestamp`.
    """

    hours: typing.Optional[int] = pydantic.Field(default=None)
    """
    Hours of day in 24 hour format. Should be from 0 to 23. An API may choose to allow the value "24:00:00" for scenarios like business closing time.
    """

    minutes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minutes of hour of day. Must be from 0 to 59.
    """

    nanos: typing.Optional[int] = pydantic.Field(default=None)
    """
    Fractions of seconds in nanoseconds. Must be from 0 to 999,999,999.
    """

    seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    Seconds of minutes of the time. Must normally be from 0 to 59. An API may allow the value 60 if it allows leap-seconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
