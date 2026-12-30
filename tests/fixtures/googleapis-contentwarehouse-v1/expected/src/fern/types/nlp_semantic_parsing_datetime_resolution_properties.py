

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_datetime_resolution_properties_meridiem import (
    NlpSemanticParsingDatetimeResolutionPropertiesMeridiem,
)
from .nlp_semantic_parsing_datetime_resolution_properties_metadata import (
    NlpSemanticParsingDatetimeResolutionPropertiesMetadata,
)


class NlpSemanticParsingDatetimeResolutionProperties(UniversalBaseModel):
    """
    Encapsulates metadata about the query span resolved here.
    """

    meridiem: typing.Optional[NlpSemanticParsingDatetimeResolutionPropertiesMeridiem] = pydantic.Field(default=None)
    """
    Simple enum container for exporting meridiem mentions. Note: this is marked as deprecated as we are moving to properly parse expressions with explicit meridiem information.
    """

    metadata: typing.Optional[NlpSemanticParsingDatetimeResolutionPropertiesMetadata] = pydantic.Field(default=None)
    """
    Encodes whether the datetime was phrased in a specific way, see enum above.
    """

    relative: typing.Optional["NlpSemanticParsingDatetimeRelativeDateTime"] = pydantic.Field(default=None)
    """
    Expresses the relative DateTime query that gave rise to these grounded semantics.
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
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime

update_forward_refs(
    NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
)
