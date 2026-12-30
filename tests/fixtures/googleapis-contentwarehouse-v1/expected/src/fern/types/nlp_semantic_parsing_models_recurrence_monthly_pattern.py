

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_recurrence_monthly_pattern_week_day import (
    NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay,
)


class NlpSemanticParsingModelsRecurrenceMonthlyPattern(UniversalBaseModel):
    """
    Pattern for a MONTHLY recurrence. A MONTHLY recurrence may be specified in four different ways. These fields should be set in a mutually exclusive way, i.e.: ((month_day OR last_day) XOR (week_day AND (week_day_number OR last_week))) 1. Absolute days of the month (i.e. the 1st and 15th) or relative day from the end of the month (i.e. -1 for last day, -2 for second-to-last day). Set month_day. 2. [Deprecated] Relative last day of the month. Represented as a boolean since the last absolute day number is dependent on the month. This is just a short-cut for month_day=-1 and is deprecated. Set last_day=true. 3. The nth (or nth-last) specific weekday of the month. For example, the 3rd Wednesday of the month. This represents the 3rd instance of a Wednesday of the month, regardless of what weekday the month started on. It does not necessarily mean the Wednesday on the 3rd week of the month. 4. [Deprecated] The last specific weekday of the month. For example, the last Thursday of the month. This is a short-cut for week_day_number=-1.
    """

    last_day: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lastDay"),
        pydantic.Field(
            alias="lastDay",
            description="Special flag to indicate the last day of the month, equivalent to setting month_day to -1. Deprecated, use month_day=-1 instead.",
        ),
    ] = None
    """
    Special flag to indicate the last day of the month, equivalent to setting month_day to -1. Deprecated, use month_day=-1 instead.
    """

    last_week: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lastWeek"),
        pydantic.Field(
            alias="lastWeek",
            description="Special flag to indicate a week_day in the last week of the month, as this cannot be captured by week_day_number. Deprecated, use week_day_number=-1 instead.",
        ),
    ] = None
    """
    Special flag to indicate a week_day in the last week of the month, as this cannot be captured by week_day_number. Deprecated, use week_day_number=-1 instead.
    """

    month_day: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="monthDay"),
        pydantic.Field(
            alias="monthDay",
            description="Absolute day of the month (if positive) or relative day from the end of the month (if negative). Example: 2nd and 20th of the month [2, 20]. Example: Last day of the month [-1]. Positive values should correspond to actual calendar day number (indexing starts at 1).",
        ),
    ] = None
    """
    Absolute day of the month (if positive) or relative day from the end of the month (if negative). Example: 2nd and 20th of the month [2, 20]. Example: Last day of the month [-1]. Positive values should correspond to actual calendar day number (indexing starts at 1).
    """

    week_day: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay],
        FieldMetadata(alias="weekDay"),
        pydantic.Field(
            alias="weekDay",
            description="For capturing the nth weekday of the month. Use together with week_day_number or last_week to specify n.",
        ),
    ] = None
    """
    For capturing the nth weekday of the month. Use together with week_day_number or last_week to specify n.
    """

    week_day_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="weekDayNumber"),
        pydantic.Field(
            alias="weekDayNumber",
            description="The nth occurrence of week_day to match. I.e. For 3rd Wednesday of the month, week_day = WEDNESDAY and week_day_number = 3. Values beyond the end of the month are skipped. If negative, this is interpreted as the nth-to-last occurrence of the week day in the month. I.e. for last Thursday of the month, week_day = THURSDAY and week_day_number = -1.",
        ),
    ] = None
    """
    The nth occurrence of week_day to match. I.e. For 3rd Wednesday of the month, week_day = WEDNESDAY and week_day_number = 3. Values beyond the end of the month are skipped. If negative, this is interpreted as the nth-to-last occurrence of the week day in the month. I.e. for last Thursday of the month, week_day = THURSDAY and week_day_number = -1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
