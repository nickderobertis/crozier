

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_event import NlpSemanticParsingDatetimeEvent
from .nlp_semantic_parsing_datetime_target_to_fetch_fuzzy_range import NlpSemanticParsingDatetimeTargetToFetchFuzzyRange
from .nlp_semantic_parsing_datetime_target_to_fetch_month import NlpSemanticParsingDatetimeTargetToFetchMonth
from .nlp_semantic_parsing_datetime_target_to_fetch_quarter import NlpSemanticParsingDatetimeTargetToFetchQuarter
from .nlp_semantic_parsing_datetime_target_to_fetch_reference import NlpSemanticParsingDatetimeTargetToFetchReference
from .nlp_semantic_parsing_datetime_target_to_fetch_season import NlpSemanticParsingDatetimeTargetToFetchSeason
from .nlp_semantic_parsing_datetime_target_to_fetch_unit import NlpSemanticParsingDatetimeTargetToFetchUnit
from .nlp_semantic_parsing_datetime_target_to_fetch_weekday_item import (
    NlpSemanticParsingDatetimeTargetToFetchWeekdayItem,
)


class NlpSemanticParsingDatetimeTargetToFetch(UniversalBaseModel):
    """
    Next field: 9
    """

    event: typing.Optional[NlpSemanticParsingDatetimeEvent] = None
    fuzzy_range: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeTargetToFetchFuzzyRange],
        FieldMetadata(alias="fuzzyRange"),
        pydantic.Field(alias="fuzzyRange"),
    ] = None
    month: typing.Optional[NlpSemanticParsingDatetimeTargetToFetchMonth] = None
    quarter: typing.Optional[NlpSemanticParsingDatetimeTargetToFetchQuarter] = None
    reference: typing.Optional[NlpSemanticParsingDatetimeTargetToFetchReference] = None
    season: typing.Optional[NlpSemanticParsingDatetimeTargetToFetchSeason] = None
    unit: typing.Optional[NlpSemanticParsingDatetimeTargetToFetchUnit] = pydantic.Field(default=None)
    """
    Unnamed target: "week", "month" etc. E.g., "1st week of April".
    """

    weekday: typing.Optional[typing.List[NlpSemanticParsingDatetimeTargetToFetchWeekdayItem]] = pydantic.Field(
        default=None
    )
    """
    Named target: only one of the following is expected.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
