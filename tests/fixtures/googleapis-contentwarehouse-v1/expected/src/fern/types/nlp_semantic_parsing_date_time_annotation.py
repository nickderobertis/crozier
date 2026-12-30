

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_date_time_annotation_date_type import NlpSemanticParsingDateTimeAnnotationDateType
from .nlp_semantic_parsing_date_time_annotation_end_weekday import NlpSemanticParsingDateTimeAnnotationEndWeekday
from .nlp_semantic_parsing_date_time_annotation_start_weekday import NlpSemanticParsingDateTimeAnnotationStartWeekday
from .nlp_semantic_parsing_date_time_annotation_time_type import NlpSemanticParsingDateTimeAnnotationTimeType


class NlpSemanticParsingDateTimeAnnotation(UniversalBaseModel):
    """
    Example: "Remind me to go to the store on (Friday) (9am)" would output two non-overlapping and unrelated annotations. One would have a start_date = Friday and the other would have start_time = 9am. It's possible for Friday to be one of several upcoming Friday's, so start_date is a repeated field. Next ID: 10
    """

    date_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotationDateType],
        FieldMetadata(alias="dateType"),
        pydantic.Field(alias="dateType"),
    ] = None
    end_date: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="endDate"), pydantic.Field(alias="endDate")
    ] = None
    end_time: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="endTime"), pydantic.Field(alias="endTime")
    ] = None
    end_weekday: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotationEndWeekday],
        FieldMetadata(alias="endWeekday"),
        pydantic.Field(alias="endWeekday"),
    ] = None
    raw_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rawText"), pydantic.Field(alias="rawText")
    ] = None
    start_date: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="startDate"),
        pydantic.Field(
            alias="startDate",
            description="NOTE: None of these are co-indexed. If the query is 'morning', there could be multiple start_time's, start_date's, end_date's, and end_time's, and they do not correspond to one another in any structured way.",
        ),
    ] = None
    """
    NOTE: None of these are co-indexed. If the query is 'morning', there could be multiple start_time's, start_date's, end_date's, and end_time's, and they do not correspond to one another in any structured way.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="startTime"), pydantic.Field(alias="startTime")
    ] = None
    start_weekday: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotationStartWeekday],
        FieldMetadata(alias="startWeekday"),
        pydantic.Field(alias="startWeekday"),
    ] = None
    time_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDateTimeAnnotationTimeType],
        FieldMetadata(alias="timeType"),
        pydantic.Field(alias="timeType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
