

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_range_fuzzy_range import NlpSemanticParsingDatetimeRangeFuzzyRange
from .nlp_semantic_parsing_datetime_range_metadata import NlpSemanticParsingDatetimeRangeMetadata
from .nlp_semantic_parsing_datetime_range_range_modifier import NlpSemanticParsingDatetimeRangeRangeModifier
from .nlp_semantic_parsing_datetime_range_symbolic_value import NlpSemanticParsingDatetimeRangeSymbolicValue


class NlpSemanticParsingDatetimeRange(UniversalBaseModel):
    """
    Range has 4 use cases: 1. with an explicit begin and an explicit end, e.g. "from Monday to Wednesday." Both |begin| and |end| are filled in this case. 2. a point date/time expression is used as a range at a finer granularity. E.g., in "first Monday of this month", "this month" is used as a range. In this case, only |begin| will be filled and the |end| will be filled during the grounding process. 3. a fuzzy date/time range such as "morning" or "evening." 4. with a relative begin and a relative end, e.g. "from yesterday to next Monday." Note: this may be used in a mixture of exact/relative begin and end. Next available ID: 14.
    """

    begin: typing.Optional["NlpSemanticParsingDatetimeAbsoluteDateTime"] = pydantic.Field(default=None)
    """
    Deprecated fields. Do NOT use.
    """

    begin_relative: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeRelativeDateTime"],
        FieldMetadata(alias="beginRelative"),
        pydantic.Field(alias="beginRelative"),
    ] = None
    duration: typing.Optional["NlpSemanticParsingDatetimeQuantity"] = pydantic.Field(default=None)
    """
    if |duration| is set, one field from start or finish must be populated, but not both. |exclusive| value is still relevant to decide if the endpoints of the range are included in the range (value defined in the start/finish fields as well as the datetime value resulting of offseting the duration over the given range endpoint).
    """

    end: typing.Optional["NlpSemanticParsingDatetimeAbsoluteDateTime"] = None
    end_relative: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeRelativeDateTime"],
        FieldMetadata(alias="endRelative"),
        pydantic.Field(alias="endRelative"),
    ] = None
    exclusive: typing.Optional[bool] = None
    finish: typing.Optional["NlpSemanticParsingDatetimeDateTime"] = None
    fuzzy_range: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeRangeFuzzyRange],
        FieldMetadata(alias="fuzzyRange"),
        pydantic.Field(alias="fuzzyRange"),
    ] = None
    metadata: typing.Optional[NlpSemanticParsingDatetimeRangeMetadata] = None
    properties: typing.Optional["NlpSemanticParsingDatetimeResolutionProperties"] = None
    range_modifier: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeRangeRangeModifier],
        FieldMetadata(alias="rangeModifier"),
        pydantic.Field(
            alias="rangeModifier",
            description="Modifier that return the appropriate subrange. For more information, see the description of RangeOfDateTimeModifier. Example: * *late* morning",
        ),
    ] = None
    """
    Modifier that return the appropriate subrange. For more information, see the description of RangeOfDateTimeModifier. Example: * *late* morning
    """

    start: typing.Optional["NlpSemanticParsingDatetimeDateTime"] = pydantic.Field(default=None)
    """
    |start| and |finish| are inclusive unless exclusive field is true. the values in start and finish can be an absolute point, a relative or another range. Recurrences and repeated values are not expected/allowed.
    """

    symbolic_value: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeRangeSymbolicValue],
        FieldMetadata(alias="symbolicValue"),
        pydantic.Field(
            alias="symbolicValue",
            description='The field is set if the range is the result of resolving/grounding a relative datetime expression referring to a part of the day. E.g. "morning", "afternoon", "evening", "night", "tonight", etc.',
        ),
    ] = None
    """
    The field is set if the range is the result of resolving/grounding a relative datetime expression referring to a part of the day. E.g. "morning", "afternoon", "evening", "night", "tonight", etc.
    """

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
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime
from .nlp_semantic_parsing_datetime_quantity import NlpSemanticParsingDatetimeQuantity

update_forward_refs(
    NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeQuantity=NlpSemanticParsingDatetimeQuantity,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
)
