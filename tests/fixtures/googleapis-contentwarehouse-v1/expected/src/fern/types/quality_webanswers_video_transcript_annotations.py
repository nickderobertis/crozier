

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .indexing_videos_asr_transcript_repair_annotation import IndexingVideosAsrTranscriptRepairAnnotation
from .quality_webanswers_video_transcript_annotations_transcript_source import (
    QualityWebanswersVideoTranscriptAnnotationsTranscriptSource,
)
from .quality_webanswers_video_you_tube_caption_timing_info_annotations import (
    QualityWebanswersVideoYouTubeCaptionTimingInfoAnnotations,
)
from .repository_webref_webref_entities import RepositoryWebrefWebrefEntities
from .sentence_boundary_annotations import SentenceBoundaryAnnotations


class QualityWebanswersVideoTranscriptAnnotations(UniversalBaseModel):
    amarna_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="amarnaDocid"),
        pydantic.Field(
            alias="amarnaDocid", description="Should precisely match the amarna_docid in ContentBasedVideoMetadata."
        ),
    ] = None
    """
    Should precisely match the amarna_docid in ContentBasedVideoMetadata.
    """

    asr_repair: typing_extensions.Annotated[
        typing.Optional[IndexingVideosAsrTranscriptRepairAnnotation],
        FieldMetadata(alias="asrRepair"),
        pydantic.Field(alias="asrRepair", description="The results of ASR transcript quality analysis."),
    ] = None
    """
    The results of ASR transcript quality analysis.
    """

    lang: typing.Optional[str] = pydantic.Field(default=None)
    """
    The language of the transcript as recorded in Amarna.
    """

    punctuated_transcript: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="punctuatedTranscript"), pydantic.Field(alias="punctuatedTranscript")
    ] = None
    saft_document: typing_extensions.Annotated[
        typing.Optional["NlpSaftDocument"], FieldMetadata(alias="saftDocument"), pydantic.Field(alias="saftDocument")
    ] = None
    saft_sentence_boundary: typing_extensions.Annotated[
        typing.Optional[SentenceBoundaryAnnotations],
        FieldMetadata(alias="saftSentenceBoundary"),
        pydantic.Field(alias="saftSentenceBoundary"),
    ] = None
    timing_info: typing_extensions.Annotated[
        typing.Optional[QualityWebanswersVideoYouTubeCaptionTimingInfoAnnotations],
        FieldMetadata(alias="timingInfo"),
        pydantic.Field(
            alias="timingInfo",
            description="Timing information that maps sentence boundaries in the punctuated transcript with timing offsets for the start and end of those sentences.",
        ),
    ] = None
    """
    Timing information that maps sentence boundaries in the punctuated transcript with timing offsets for the start and end of those sentences.
    """

    transcript_source: typing_extensions.Annotated[
        typing.Optional[QualityWebanswersVideoTranscriptAnnotationsTranscriptSource],
        FieldMetadata(alias="transcriptSource"),
        pydantic.Field(alias="transcriptSource"),
    ] = None
    webref_entities: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefWebrefEntities],
        FieldMetadata(alias="webrefEntities"),
        pydantic.Field(alias="webrefEntities"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_saft_document import NlpSaftDocument

update_forward_refs(QualityWebanswersVideoTranscriptAnnotations, NlpSaftDocument=NlpSaftDocument)
