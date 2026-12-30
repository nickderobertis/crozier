

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_date_time_annotation import NlpSemanticParsingDateTimeAnnotation


class NlpSemanticParsingModelsRecurrenceRecurrenceStart(UniversalBaseModel):
    """
    The start of the recurrence can be represented either as a DateTime or a timestamp in milliseconds from UTC epoch. Exactly one of the fields of this message must be set.
    """

    start_date_time: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotation],
        FieldMetadata(alias="startDateTime"),
        pydantic.Field(
            alias="startDateTime",
            description="Only the year/month/day portion are used to find the start date of the recurrence. To specify a time or period of each instance, use DailyPattern.",
        ),
    ] = None
    """
    Only the year/month/day portion are used to find the start date of the recurrence. To specify a time or period of each instance, use DailyPattern.
    """

    start_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startMillis"),
        pydantic.Field(alias="startMillis", description="Deprecated - prefer start_date_time.absolute_time_ms."),
    ] = None
    """
    Deprecated - prefer start_date_time.absolute_time_ms.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
