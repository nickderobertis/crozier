

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_recurrence_daily_pattern import NlpSemanticParsingModelsRecurrenceDailyPattern
from .nlp_semantic_parsing_models_recurrence_frequency import NlpSemanticParsingModelsRecurrenceFrequency
from .nlp_semantic_parsing_models_recurrence_monthly_pattern import NlpSemanticParsingModelsRecurrenceMonthlyPattern
from .nlp_semantic_parsing_models_recurrence_recurrence_end import NlpSemanticParsingModelsRecurrenceRecurrenceEnd
from .nlp_semantic_parsing_models_recurrence_recurrence_start import NlpSemanticParsingModelsRecurrenceRecurrenceStart
from .nlp_semantic_parsing_models_recurrence_weekly_pattern import NlpSemanticParsingModelsRecurrenceWeeklyPattern
from .nlp_semantic_parsing_models_recurrence_yearly_pattern import NlpSemanticParsingModelsRecurrenceYearlyPattern


class NlpSemanticParsingModelsRecurrence(UniversalBaseModel):
    """
    Recurrence rule for specifying date- and time-based repetition for tasks. Next id: 12.
    """

    daily_pattern: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceDailyPattern],
        FieldMetadata(alias="dailyPattern"),
        pydantic.Field(
            alias="dailyPattern",
            description='Optional. Specifies when in the day the task should occur. Applies to all frequencies DAILY and greater. If absent, the repeating tasks are considered "all day" type.',
        ),
    ] = None
    """
    Optional. Specifies when in the day the task should occur. Applies to all frequencies DAILY and greater. If absent, the repeating tasks are considered "all day" type.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="This field of the Recurrence message should not in general be used by outside clients of the grammar. It is intended to be used internally in Aqua for evaluation purposes. The rationale is that token counts depend on the particular tokenization used in Aqua which may be different from the one used by the client and may change from time to time. Outside clients should not create a dependency on the current tokenization used in Aqua.",
        ),
    ] = None
    """
    This field of the Recurrence message should not in general be used by outside clients of the grammar. It is intended to be used internally in Aqua for evaluation purposes. The rationale is that token counts depend on the particular tokenization used in Aqua which may be different from the one used by the client and may change from time to time. Outside clients should not create a dependency on the current tokenization used in Aqua.
    """

    every: typing.Optional[int] = pydantic.Field(default=None)
    """
    Multiplier on the frequency of the recurrence. Use this to specify patterns that recur every X days, months, years, etc. Example: [remind me to call mom every 2nd week]. Default is 1 (every day, every month, every year). Floating point numbers are understood and rounded to the nearest integer. E.g. "every 2.8 months" => (every 3)
    """

    frequency: typing.Optional[NlpSemanticParsingModelsRecurrenceFrequency] = pydantic.Field(default=None)
    """
    Required. The high-level frequency of the recurrence.
    """

    monthly_pattern: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceMonthlyPattern],
        FieldMetadata(alias="monthlyPattern"),
        pydantic.Field(
            alias="monthlyPattern",
            description="Specify a monthly recurrence. Valid and required for MONTHLY frequencies only.",
        ),
    ] = None
    """
    Specify a monthly recurrence. Valid and required for MONTHLY frequencies only.
    """

    num_instances_in_frequency: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numInstancesInFrequency"),
        pydantic.Field(
            alias="numInstancesInFrequency",
            description='How many times the task should be repeated within the frequency interval. Floating point numbers are understood and rounded to the nearest integer. E.g. "3.8 times per week" => (num_instances_in_frequency 4)',
        ),
    ] = None
    """
    How many times the task should be repeated within the frequency interval. Floating point numbers are understood and rounded to the nearest integer. E.g. "3.8 times per week" => (num_instances_in_frequency 4)
    """

    recurrence_end: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceRecurrenceEnd],
        FieldMetadata(alias="recurrenceEnd"),
        pydantic.Field(alias="recurrenceEnd", description="Required. The end condition for the recurrence."),
    ] = None
    """
    Required. The end condition for the recurrence.
    """

    recurrence_start: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceRecurrenceStart],
        FieldMetadata(alias="recurrenceStart"),
        pydantic.Field(alias="recurrenceStart", description="Required. The start of the recurrence."),
    ] = None
    """
    Required. The start of the recurrence.
    """

    time: typing.Optional["NlpSemanticParsingDatetimeDateTime"] = pydantic.Field(default=None)
    """
    Optional time included with some types of recurrence phrases, such as "every morning".
    """

    weekly_pattern: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceWeeklyPattern],
        FieldMetadata(alias="weeklyPattern"),
        pydantic.Field(
            alias="weeklyPattern",
            description="Specify a weekly recurrence. Valid and required for WEEKLY frequencies only.",
        ),
    ] = None
    """
    Specify a weekly recurrence. Valid and required for WEEKLY frequencies only.
    """

    yearly_pattern: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceYearlyPattern],
        FieldMetadata(alias="yearlyPattern"),
        pydantic.Field(
            alias="yearlyPattern", description="Specify a yearly recurrence. Valid only for YEARLY frequencies."
        ),
    ] = None
    """
    Specify a yearly recurrence. Valid only for YEARLY frequencies.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData
from .nlp_semantic_parsing_datetime_absolute_date_time import NlpSemanticParsingDatetimeAbsoluteDateTime
from .nlp_semantic_parsing_datetime_date_time import NlpSemanticParsingDatetimeDateTime
from .nlp_semantic_parsing_datetime_date_time_property import NlpSemanticParsingDatetimeDateTimeProperty
from .nlp_semantic_parsing_datetime_fetched_relative_date_time import NlpSemanticParsingDatetimeFetchedRelativeDateTime
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime

update_forward_refs(
    NlpSemanticParsingModelsRecurrence,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
)
