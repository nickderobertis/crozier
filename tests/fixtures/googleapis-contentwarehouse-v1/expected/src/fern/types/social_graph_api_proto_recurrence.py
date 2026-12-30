

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_date_time import GoogleTypeDateTime
from .social_graph_api_proto_daily_recurrence import SocialGraphApiProtoDailyRecurrence
from .social_graph_api_proto_monthly_recurrence import SocialGraphApiProtoMonthlyRecurrence
from .social_graph_api_proto_recurrence_repeat_forever import SocialGraphApiProtoRecurrenceRepeatForever
from .social_graph_api_proto_single_recurrence import SocialGraphApiProtoSingleRecurrence
from .social_graph_api_proto_weekly_recurrence import SocialGraphApiProtoWeeklyRecurrence
from .social_graph_api_proto_yearly_recurrence import SocialGraphApiProtoYearlyRecurrence


class SocialGraphApiProtoRecurrence(UniversalBaseModel):
    """
    Flexible Recurrence proto to be used with People Prompts. Examples: Single recurrence that occurs on a specific date: single_recurrence { date { year: 2022 month: 11 day: 17 } } Yearly recurrence such as a birthday or anniversary: yearly_recurrence { monthly_pattern { monthly_day_recurrence { month_day: 17 } } months: JULY } Weekly reccurrence such as: every two weeks on Monday: every: 2 weekly_recurrence { week_day: MONDAY } Monthly recurrence such as: third Thursday of every month: monthly_recurrence { monthly_weekday_recurrence { week_day: THURSDAY week_day_number: 3 } } Used in PeopleAPI layers + FBS/ContactsService (not in ProfileService) The canonical recurrence validation function is located here: http://google3/java/com/google/social/people/prompts/util/PromptValidators.java?q=func:%5CbvalidateRecurrence%5Cb
    """

    daily_recurrence: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoDailyRecurrence],
        FieldMetadata(alias="dailyRecurrence"),
        pydantic.Field(alias="dailyRecurrence"),
    ] = None
    every: typing.Optional[int] = pydantic.Field(default=None)
    """
    Multiplier on the frequency of the recurrence. Use this to specify patterns that recur every X days, months, years, etc. Must be a positive int. Example: [remind me to call mom every 2nd week]. If this field isn't set, it will default to 1 (every day,every week, etc). This field is ignored when recurrence_data is a SingleRecurrence. Optional.
    """

    monthly_recurrence: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoMonthlyRecurrence],
        FieldMetadata(alias="monthlyRecurrence"),
        pydantic.Field(alias="monthlyRecurrence"),
    ] = None
    recurrence_end_date: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDateTime],
        FieldMetadata(alias="recurrenceEndDate"),
        pydantic.Field(alias="recurrenceEndDate", description="Ends at abstract DateTime. (inclusive)"),
    ] = None
    """
    Ends at abstract DateTime. (inclusive)
    """

    recurrence_start: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDateTime],
        FieldMetadata(alias="recurrenceStart"),
        pydantic.Field(
            alias="recurrenceStart",
            description="The start of the recurrence can be represented as a DateTime. This field is ignored when recurrence_data is a SingleRecurrence.",
        ),
    ] = None
    """
    The start of the recurrence can be represented as a DateTime. This field is ignored when recurrence_data is a SingleRecurrence.
    """

    repeat_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="repeatCount"),
        pydantic.Field(
            alias="repeatCount",
            description="Will repeat only a finite number of times. This is the original number of times the recurrence will repeat and not how many times are left for it to repeat. This end type is not currently supported.",
        ),
    ] = None
    """
    Will repeat only a finite number of times. This is the original number of times the recurrence will repeat and not how many times are left for it to repeat. This end type is not currently supported.
    """

    repeat_forever: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoRecurrenceRepeatForever],
        FieldMetadata(alias="repeatForever"),
        pydantic.Field(alias="repeatForever", description="Will continue to repeat until prompt is deleted."),
    ] = None
    """
    Will continue to repeat until prompt is deleted.
    """

    single_recurrence: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoSingleRecurrence],
        FieldMetadata(alias="singleRecurrence"),
        pydantic.Field(alias="singleRecurrence"),
    ] = None
    weekly_recurrence: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoWeeklyRecurrence],
        FieldMetadata(alias="weeklyRecurrence"),
        pydantic.Field(alias="weeklyRecurrence"),
    ] = None
    yearly_recurrence: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoYearlyRecurrence],
        FieldMetadata(alias="yearlyRecurrence"),
        pydantic.Field(alias="yearlyRecurrence"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
