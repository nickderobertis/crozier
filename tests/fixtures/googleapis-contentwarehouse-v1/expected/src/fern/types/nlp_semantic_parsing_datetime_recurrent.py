

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_recurrent_metadata import NlpSemanticParsingDatetimeRecurrentMetadata
from .nlp_semantic_parsing_datetime_recurrent_unit import NlpSemanticParsingDatetimeRecurrentUnit
from .nlp_semantic_parsing_datetime_target_to_fetch import NlpSemanticParsingDatetimeTargetToFetch


class NlpSemanticParsingDatetimeRecurrent(UniversalBaseModel):
    """
    expressions: "every Monday after December 1" "every morning starting from this Friday". Note: if a recurrent DATE/TIME expression is bounded (limited by a finite interval or a finite count), e.g., "every monday in the next 3 months", "... at 11:00am every Monday for 4 times" the grammar will resolve it to a finite number of |range|s. Next available ID: 17.
    """

    count_restriction: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="countRestriction"),
        pydantic.Field(alias="countRestriction", description="How many times it repeats."),
    ] = None
    """
    How many times it repeats.
    """

    exception: typing.Optional[typing.List["NlpSemanticParsingDatetimeDateTime"]] = pydantic.Field(default=None)
    """
    An arbitrary exception to the recurrence. This can be an absolute point, a relative, a range or a recurrent expression. Examples: * "every Tuesday except for July 13th 2021" * "every Tuesday except for July 13th and November 2nd" * "every second Monday except during the summer" * "everyday except Thursdays" * "every Friday, except from October 1st to October 22nd"
    """

    frequency: typing.Optional[int] = pydantic.Field(default=None)
    """
    |frequency| is used to represent the frequency of the recurrence over a given recurrent period. E.g. "twice a week", "once a month". An unknown frequency is represented with 0, as in just "repeating".
    """

    metadata: typing.Optional[NlpSemanticParsingDatetimeRecurrentMetadata] = None
    period: typing.Optional[int] = pydantic.Field(default=None)
    """
    |period| and |unit| specify how often |start_point| or |start_range| repeats. |period| should not be 0.
    """

    range_restriction: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeRange"],
        FieldMetadata(alias="rangeRestriction"),
        pydantic.Field(alias="rangeRestriction"),
    ] = None
    relative_range_restriction: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeRelativeDateTime"],
        FieldMetadata(alias="relativeRangeRestriction"),
        pydantic.Field(alias="relativeRangeRestriction"),
    ] = None
    restriction: typing.Optional["NlpSemanticParsingDatetimeDateTime"] = pydantic.Field(default=None)
    """
    A recurrent expression can be restricted by either a datetime |restriction| or |count_restriction| below. The restriction datetime can be expressed as an explicit range a relative datetime expression, a datetime point or a recurrent datetime. E.g. "every monday [next month]", "every second tuesday [this year]", etc. If |period| is > 0 and |restriction| is not set, repeat indefinitely. Note that this can support recurrent expressions as |restriction| as well. For example in the expression "every monday on [every other month]" where [every other month] is a restriction expressed as a recurrent datetime.
    """

    start: typing.Optional[typing.List["NlpSemanticParsingDatetimeDateTime"]] = pydantic.Field(default=None)
    """
    |start| is used to represent the starting points, ranges or relative datetims in a recurrent expression, for example: "every morning", (range) "everyday at 5 pm", (point) "every second monday" (relative) |start| should never contain a recurrent element.
    """

    start_point: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingDatetimeAbsoluteDateTime"]],
        FieldMetadata(alias="startPoint"),
        pydantic.Field(alias="startPoint", description="DO NOT USE: deprecated fields soon to be removed."),
    ] = None
    """
    DO NOT USE: deprecated fields soon to be removed.
    """

    start_range: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingDatetimeRange"]],
        FieldMetadata(alias="startRange"),
        pydantic.Field(alias="startRange"),
    ] = None
    start_relative: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingDatetimeRelativeDateTime"]],
        FieldMetadata(alias="startRelative"),
        pydantic.Field(alias="startRelative"),
    ] = None
    target: typing.Optional[NlpSemanticParsingDatetimeTargetToFetch] = pydantic.Field(default=None)
    """
    The target to be fetched. This could be a named day-of-week or month (e.g., "Monday", "April"), or a date/time unit (e.g., "day", "week", "month").
    """

    time_interval: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeQuantity"],
        FieldMetadata(alias="timeInterval"),
        pydantic.Field(
            alias="timeInterval",
            description='|time_interval| is a time amount or duration, used to described the time interval between the instances of the recurrence. (e.g. "every 3 hours", "every 35 minutes", "every 2 months and 15 days", etc)',
        ),
    ] = None
    """
    |time_interval| is a time amount or duration, used to described the time interval between the instances of the recurrence. (e.g. "every 3 hours", "every 35 minutes", "every 2 months and 15 days", etc)
    """

    unit: typing.Optional[NlpSemanticParsingDatetimeRecurrentUnit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_datetime_absolute_date_time import NlpSemanticParsingDatetimeAbsoluteDateTime
from .nlp_semantic_parsing_datetime_date_time import NlpSemanticParsingDatetimeDateTime
from .nlp_semantic_parsing_datetime_date_time_property import NlpSemanticParsingDatetimeDateTimeProperty
from .nlp_semantic_parsing_datetime_fetched_relative_date_time import NlpSemanticParsingDatetimeFetchedRelativeDateTime
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime
from .nlp_semantic_parsing_datetime_quantity import NlpSemanticParsingDatetimeQuantity

update_forward_refs(
    NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeQuantity=NlpSemanticParsingDatetimeQuantity,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
)
