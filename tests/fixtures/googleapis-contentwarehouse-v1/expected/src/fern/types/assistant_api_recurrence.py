

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_date import AssistantApiDate
from .assistant_api_date_time_range import AssistantApiDateTimeRange


class AssistantApiRecurrence(UniversalBaseModel):
    """
    Date-based recurrences specify repeating events. Conceptually, a recurrence is a (possibly unbounded) sequence of dates on which an event falls, described by a list of constraints. A date is in a recurrence if and only if it satisfies all of the constraints. Note that devices may support some constraints, but not all.
    """

    begin: typing.Optional[AssistantApiDate] = pydantic.Field(default=None)
    """
    The first day of the recurrence. If begin is not set, then the reminder will start infinitely in the past.
    """

    blacklisted_ranges: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiDateTimeRange]],
        FieldMetadata(alias="blacklistedRanges"),
        pydantic.Field(alias="blacklistedRanges", description="A list of blacklisted dates to skip the alarm on."),
    ] = None
    """
    A list of blacklisted dates to skip the alarm on.
    """

    day_of_month: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="dayOfMonth"),
        pydantic.Field(
            alias="dayOfMonth",
            description="Specifies the date in a month. For example, if day_of_month is 15, then it represent the 15th day of the specified month.",
        ),
    ] = None
    """
    Specifies the date in a month. For example, if day_of_month is 15, then it represent the 15th day of the specified month.
    """

    day_of_week: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="dayOfWeek"),
        pydantic.Field(
            alias="dayOfWeek",
            description="Specifies a weekly or daily recurrence. Constraint: The date falls on one of these days of the week, in 0...6 (Sunday...Saturday).",
        ),
    ] = None
    """
    Specifies a weekly or daily recurrence. Constraint: The date falls on one of these days of the week, in 0...6 (Sunday...Saturday).
    """

    end: typing.Optional[AssistantApiDate] = pydantic.Field(default=None)
    """
    The last day of the recurrence.
    """

    every: typing.Optional[int] = pydantic.Field(default=None)
    """
    Multiplier on the frequency of the recurrence. Use this to specify patterns that recur every X days, months, years, etc. Example: [remind me to call mom every 2nd week]. Default is 1 (every day, every month, every year).
    """

    month_of_year: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="monthOfYear"),
        pydantic.Field(
            alias="monthOfYear",
            description="Specifies the month in a year. Constrain: the month falls on one of these months, in 1, 2, ... 12 (January...December).",
        ),
    ] = None
    """
    Specifies the month in a year. Constrain: the month falls on one of these months, in 1, 2, ... 12 (January...December).
    """

    num_occurrences: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numOccurrences"),
        pydantic.Field(
            alias="numOccurrences", description="The number of occurrences after which the recurrence should end."
        ),
    ] = None
    """
    The number of occurrences after which the recurrence should end.
    """

    week_of_month: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="weekOfMonth"),
        pydantic.Field(
            alias="weekOfMonth",
            description="Specifies the index of week in a month. For example, the second Tuesday every month, in this case, week_of_month should be 2.",
        ),
    ] = None
    """
    Specifies the index of week in a month. For example, the second Tuesday every month, in this case, week_of_month should be 2.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
