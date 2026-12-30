

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_videos_asr_transcript_repair_annotation_gibberish_result import (
    IndexingVideosAsrTranscriptRepairAnnotationGibberishResult,
)


class IndexingVideosAsrTranscriptRepairAnnotation(UniversalBaseModel):
    """
    This proto captures the output of analyses that ran on Automatic Speech Recogntion produced by the recognizer.
    """

    gibberish_result: typing_extensions.Annotated[
        typing.Optional[IndexingVideosAsrTranscriptRepairAnnotationGibberishResult],
        FieldMetadata(alias="gibberishResult"),
        pydantic.Field(alias="gibberishResult"),
    ] = None
    num_gibberish_segments: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numGibberishSegments"),
        pydantic.Field(
            alias="numGibberishSegments",
            description="The number of the above segments that were classified as gibberish.",
        ),
    ] = None
    """
    The number of the above segments that were classified as gibberish.
    """

    num_segments_classified: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numSegmentsClassified"),
        pydantic.Field(
            alias="numSegmentsClassified", description="The number of ASR segments that were sent for classification."
        ),
    ] = None
    """
    The number of ASR segments that were sent for classification.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
