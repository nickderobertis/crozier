

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .copley_personal_reference_metadata import CopleyPersonalReferenceMetadata
from .copley_source_type_list import CopleySourceTypeList
from .nlp_semantic_parsing_datetime_date_time_property_date_format import (
    NlpSemanticParsingDatetimeDateTimePropertyDateFormat,
)
from .nlp_semantic_parsing_datetime_date_time_property_hour_status import (
    NlpSemanticParsingDatetimeDateTimePropertyHourStatus,
)
from .nlp_semantic_parsing_datetime_date_time_property_inferred_date_value import (
    NlpSemanticParsingDatetimeDateTimePropertyInferredDateValue,
)
from .nlp_semantic_parsing_datetime_date_time_property_metadata import (
    NlpSemanticParsingDatetimeDateTimePropertyMetadata,
)
from .nlp_semantic_parsing_datetime_date_time_property_relation_to_reference import (
    NlpSemanticParsingDatetimeDateTimePropertyRelationToReference,
)
from .nlp_semantic_parsing_datetime_date_time_property_source_calendar import (
    NlpSemanticParsingDatetimeDateTimePropertySourceCalendar,
)
from .nlp_semantic_parsing_datetime_date_time_property_time_format_item import (
    NlpSemanticParsingDatetimeDateTimePropertyTimeFormatItem,
)


class NlpSemanticParsingDatetimeDateTimeProperty(UniversalBaseModel):
    """
    DateTimeProperty contains various metadata about the DateTime interpretation. Next field: 13
    """

    date_format: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeDateTimePropertyDateFormat],
        FieldMetadata(alias="dateFormat"),
        pydantic.Field(alias="dateFormat"),
    ] = None
    expand_year_to_current: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="expandYearToCurrent"), pydantic.Field(alias="expandYearToCurrent")
    ] = None
    hour_status: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeDateTimePropertyHourStatus],
        FieldMetadata(alias="hourStatus"),
        pydantic.Field(alias="hourStatus"),
    ] = None
    inferred_date_value: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeDateTimePropertyInferredDateValue],
        FieldMetadata(alias="inferredDateValue"),
        pydantic.Field(alias="inferredDateValue"),
    ] = None
    metadata: typing.Optional[NlpSemanticParsingDatetimeDateTimePropertyMetadata] = pydantic.Field(default=None)
    """
    Note: this may be changed to a repeated field in the future.
    """

    personal_reference_metadata: typing_extensions.Annotated[
        typing.Optional[CopleyPersonalReferenceMetadata],
        FieldMetadata(alias="personalReferenceMetadata"),
        pydantic.Field(
            alias="personalReferenceMetadata",
            description="Metadata about the personal reference if the date was generated from a personal reference.",
        ),
    ] = None
    """
    Metadata about the personal reference if the date was generated from a personal reference.
    """

    relation_to_reference: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeDateTimePropertyRelationToReference],
        FieldMetadata(alias="relationToReference"),
        pydantic.Field(alias="relationToReference"),
    ] = None
    relative: typing.Optional["NlpSemanticParsingDatetimeRelativeDateTime"] = pydantic.Field(default=None)
    """
    Expresses the relative DateTime query that gave rise to these grounded semantics.
    """

    source_calendar: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeDateTimePropertySourceCalendar],
        FieldMetadata(alias="sourceCalendar"),
        pydantic.Field(alias="sourceCalendar"),
    ] = None
    source_type_list: typing_extensions.Annotated[
        typing.Optional[CopleySourceTypeList],
        FieldMetadata(alias="sourceTypeList"),
        pydantic.Field(
            alias="sourceTypeList",
            description="If the annotation was created by using personal data, we record the provenance for that data here.",
        ),
    ] = None
    """
    If the annotation was created by using personal data, we record the provenance for that data here.
    """

    time_format: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingDatetimeDateTimePropertyTimeFormatItem]],
        FieldMetadata(alias="timeFormat"),
        pydantic.Field(alias="timeFormat"),
    ] = None
    timezone_is_explicit: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="timezoneIsExplicit"),
        pydantic.Field(
            alias="timezoneIsExplicit",
            description="True iff the timezone value in AbsoluteDateTime is explicit in the annotated text or not. In the following examples the timezone is explicit: Query Timezone -------------------------- -------- 10pst Pacific Standard Time 10 utc UTC 10 sydney time Australia Eastern Time",
        ),
    ] = None
    """
    True iff the timezone value in AbsoluteDateTime is explicit in the annotated text or not. In the following examples the timezone is explicit: Query Timezone -------------------------- -------- 10pst Pacific Standard Time 10 utc UTC 10 sydney time Australia Eastern Time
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
from .nlp_semantic_parsing_datetime_fetched_relative_date_time import NlpSemanticParsingDatetimeFetchedRelativeDateTime
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime

update_forward_refs(
    NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
)
