

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_recurrence_weekly_pattern_week_day_item import (
    NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem,
)
from .nlp_semantic_parsing_models_recurrence_weekly_pattern_weekly_pattern_end import (
    NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd,
)
from .nlp_semantic_parsing_models_recurrence_weekly_pattern_weekly_pattern_start import (
    NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart,
)


class NlpSemanticParsingModelsRecurrenceWeeklyPattern(UniversalBaseModel):
    """
    Pattern for a WEEKLY recurrence. You must specify at least one week_day.
    """

    week_day: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem]],
        FieldMetadata(alias="weekDay"),
        pydantic.Field(alias="weekDay", description="Set of weekdays the recurrence applies to."),
    ] = None
    """
    Set of weekdays the recurrence applies to.
    """

    weekly_pattern_end: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd],
        FieldMetadata(alias="weeklyPatternEnd"),
        pydantic.Field(alias="weeklyPatternEnd"),
    ] = None
    weekly_pattern_start: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart],
        FieldMetadata(alias="weeklyPatternStart"),
        pydantic.Field(alias="weeklyPatternStart"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
