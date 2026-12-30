

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_date_time_annotation import NlpSemanticParsingDateTimeAnnotation


class NlpSemanticParsingModelsRecurrenceDailyPattern(UniversalBaseModel):
    """
    Pattern for when in the day the repeating task should trigger. Applies to all frequencies greater than or equal to DAILY. Exactly one of the containing fields should be set (i.e. a specific time or period).
    """

    day_period: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotation],
        FieldMetadata(alias="dayPeriod"),
        pydantic.Field(alias="dayPeriod"),
    ] = None
    time_of_day: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotation],
        FieldMetadata(alias="timeOfDay"),
        pydantic.Field(alias="timeOfDay"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
