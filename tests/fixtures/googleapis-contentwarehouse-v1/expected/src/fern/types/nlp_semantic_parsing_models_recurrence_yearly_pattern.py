

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_recurrence_monthly_pattern import NlpSemanticParsingModelsRecurrenceMonthlyPattern
from .nlp_semantic_parsing_models_recurrence_yearly_pattern_year_month_item import (
    NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem,
)


class NlpSemanticParsingModelsRecurrenceYearlyPattern(UniversalBaseModel):
    """
    Pattern for a YEARLY recurrence. A YEARLY recurrence is specified using a monthly pattern and a set of months the pattern applies to. Some examples: "Every January 16" : monthly_pattern { month_day = 16; } year_month = JANUARY; "Last day of every April and August" : monthly_pattern { last_day = true; } year_month = APRIL, AUGUST
    """

    monthly_pattern: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceMonthlyPattern],
        FieldMetadata(alias="monthlyPattern"),
        pydantic.Field(alias="monthlyPattern", description="The monthly pattern to recur."),
    ] = None
    """
    The monthly pattern to recur.
    """

    year_month: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem]],
        FieldMetadata(alias="yearMonth"),
        pydantic.Field(alias="yearMonth", description="The months of the year to apply the pattern."),
    ] = None
    """
    The months of the year to apply the pattern.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
