

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_time_zone import GoogleTypeTimeZone


class GoogleTypeDateTime(UniversalBaseModel):
    """
    Represents civil time (or occasionally physical time). This type can represent a civil time in one of a few possible ways: * When utc_offset is set and time_zone is unset: a civil time on a calendar day with a particular offset from UTC. * When time_zone is set and utc_offset is unset: a civil time on a calendar day in a particular time zone. * When neither time_zone nor utc_offset is set: a civil time on a calendar day in local time. The date is relative to the Proleptic Gregorian Calendar. If year, month, or day are 0, the DateTime is considered not to have a specific year, month, or day respectively. This type may also be used to represent a physical time if all the date and time fields are set and either case of the `time_offset` oneof is set. Consider using `Timestamp` message for physical time instead. If your use case also would like to store the user's timezone, that can be done in another field. This type is more flexible than some applications may want. Make sure to document and validate your application's limitations.
    """

    day: typing.Optional[int] = pydantic.Field(default=None)
    """
    Optional. Day of month. Must be from 1 to 31 and valid for the year and month, or 0 if specifying a datetime without a day.
    """

    hours: typing.Optional[int] = pydantic.Field(default=None)
    """
    Optional. Hours of day in 24 hour format. Should be from 0 to 23, defaults to 0 (midnight). An API may choose to allow the value "24:00:00" for scenarios like business closing time.
    """

    minutes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Optional. Minutes of hour of day. Must be from 0 to 59, defaults to 0.
    """

    month: typing.Optional[int] = pydantic.Field(default=None)
    """
    Optional. Month of year. Must be from 1 to 12, or 0 if specifying a datetime without a month.
    """

    nanos: typing.Optional[int] = pydantic.Field(default=None)
    """
    Optional. Fractions of seconds in nanoseconds. Must be from 0 to 999,999,999, defaults to 0.
    """

    seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    Optional. Seconds of minutes of the time. Must normally be from 0 to 59, defaults to 0. An API may allow the value 60 if it allows leap-seconds.
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[GoogleTypeTimeZone],
        FieldMetadata(alias="timeZone"),
        pydantic.Field(alias="timeZone", description="Time zone."),
    ] = None
    """
    Time zone.
    """

    utc_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="utcOffset"),
        pydantic.Field(
            alias="utcOffset",
            description="UTC offset. Must be whole seconds, between -18 hours and +18 hours. For example, a UTC offset of -4:00 would be represented as { seconds: -14400 }.",
        ),
    ] = None
    """
    UTC offset. Must be whole seconds, between -18 hours and +18 hours. For example, a UTC offset of -4:00 would be represented as { seconds: -14400 }.
    """

    year: typing.Optional[int] = pydantic.Field(default=None)
    """
    Optional. Year of date. Must be from 1 to 9999, or 0 if specifying a datetime without a year.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
