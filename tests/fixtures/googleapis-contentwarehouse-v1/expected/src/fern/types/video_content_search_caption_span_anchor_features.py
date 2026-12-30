

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_metric_stats import VideoContentSearchMetricStats
from .video_content_search_span_dolphin_features import VideoContentSearchSpanDolphinFeatures
from .video_content_search_span_dolphin_scores import VideoContentSearchSpanDolphinScores


class VideoContentSearchCaptionSpanAnchorFeatures(UniversalBaseModel):
    dolphin_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchSpanDolphinFeatures],
        FieldMetadata(alias="dolphinFeatures"),
        pydantic.Field(alias="dolphinFeatures", description="The features used to construct the inference example."),
    ] = None
    """
    The features used to construct the inference example.
    """

    dolphin_scores: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchSpanDolphinScores],
        FieldMetadata(alias="dolphinScores"),
        pydantic.Field(alias="dolphinScores", description="The inference result from the Dolphin span model."),
    ] = None
    """
    The inference result from the Dolphin span model.
    """

    embedding_distance: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="embeddingDistance"),
        pydantic.Field(
            alias="embeddingDistance",
            description="Embedding distances (e.g. cosine distance) to the other anchors of the same video.",
        ),
    ] = None
    """
    Embedding distances (e.g. cosine distance) to the other anchors of the same video.
    """

    post_gap_in_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="postGapInMs"),
        pydantic.Field(alias="postGapInMs", description="Time gap in ms to the next anchor. Always positive number."),
    ] = None
    """
    Time gap in ms to the next anchor. Always positive number.
    """

    pre_gap_in_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="preGapInMs"),
        pydantic.Field(
            alias="preGapInMs", description="Time gap in ms to the previous anchor. Always a positive number."
        ),
    ] = None
    """
    Time gap in ms to the previous anchor. Always a positive number.
    """

    saft_begin_token_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="saftBeginTokenIndex"),
        pydantic.Field(
            alias="saftBeginTokenIndex", description="The range of tokens in video_info.saft_doc for the anchor label."
        ),
    ] = None
    """
    The range of tokens in video_info.saft_doc for the anchor label.
    """

    saft_end_token_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="saftEndTokenIndex"), pydantic.Field(alias="saftEndTokenIndex")
    ] = None
    saft_transcript_end_char_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="saftTranscriptEndCharOffset"),
        pydantic.Field(alias="saftTranscriptEndCharOffset"),
    ] = None
    saft_transcript_start_char_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="saftTranscriptStartCharOffset"),
        pydantic.Field(
            alias="saftTranscriptStartCharOffset",
            description="The range of characters in video_info.saft_transcript for the anchor label.",
        ),
    ] = None
    """
    The range of characters in video_info.saft_transcript for the anchor label.
    """

    span_asr_confidence_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="spanAsrConfidenceStats"),
        pydantic.Field(
            alias="spanAsrConfidenceStats", description="A summary of the ASR confidence for the selected candidate."
        ),
    ] = None
    """
    A summary of the ASR confidence for the selected candidate.
    """

    span_dolphin_score: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="spanDolphinScore"),
        pydantic.Field(
            alias="spanDolphinScore",
            description="A summary of the Dolphin span token scores for the selected candidate.",
        ),
    ] = None
    """
    A summary of the Dolphin span token scores for the selected candidate.
    """

    word_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="wordCount"),
        pydantic.Field(alias="wordCount", description="Word count of the span text, tokenized with SAFT."),
    ] = None
    """
    Word count of the span text, tokenized with SAFT.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
