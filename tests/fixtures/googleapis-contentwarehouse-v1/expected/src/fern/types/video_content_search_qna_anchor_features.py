

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_qna_anchor_features_dolphin_model_type import (
    VideoContentSearchQnaAnchorFeaturesDolphinModelType,
)
from .video_content_search_qna_anchor_features_question_type import VideoContentSearchQnaAnchorFeaturesQuestionType


class VideoContentSearchQnaAnchorFeatures(UniversalBaseModel):
    """
    Features for individual Q&A anchors. Next ID: 23
    """

    answer: typing.Optional[str] = pydantic.Field(default=None)
    """
    Segment of text from the ASR.
    """

    descartes_dot_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="descartesDotScore"), pydantic.Field(alias="descartesDotScore")
    ] = None
    descartes_ranking_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="descartesRankingScore"),
        pydantic.Field(alias="descartesRankingScore"),
    ] = None
    dolphin_model_type: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchQnaAnchorFeaturesDolphinModelType],
        FieldMetadata(alias="dolphinModelType"),
        pydantic.Field(alias="dolphinModelType"),
    ] = None
    dolphin_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dolphinScore"),
        pydantic.Field(
            alias="dolphinScore",
            description="Dolphin score calculated using the question as the query, the ASR passage as the answer. See go/dolphin-models to learn more.",
        ),
    ] = None
    """
    Dolphin score calculated using the question as the query, the ASR passage as the answer. See go/dolphin-models to learn more.
    """

    edit_distance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="editDistance"),
        pydantic.Field(
            alias="editDistance",
            description="Edit distance of the question and the title from 0 to 1 where 1 is most similar.",
        ),
    ] = None
    """
    Edit distance of the question and the title from 0 to 1 where 1 is most similar.
    """

    end_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endMs"),
        pydantic.Field(alias="endMs", description="End time in milliseconds relative to the beginning of the video."),
    ] = None
    """
    End time in milliseconds relative to the beginning of the video.
    """

    ensemble_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="ensembleScore"), pydantic.Field(alias="ensembleScore")
    ] = None
    is_duplicate_of_title: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDuplicateOfTitle"),
        pydantic.Field(alias="isDuplicateOfTitle", description="True if question_title_similarity is less than 0.2."),
    ] = None
    """
    True if question_title_similarity is less than 0.2.
    """

    neon_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="neonScore"),
        pydantic.Field(alias="neonScore", description="Neon similarity of question and title."),
    ] = None
    """
    Neon similarity of question and title.
    """

    pointwise_normalized_gap_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pointwiseNormalizedGapScore"),
        pydantic.Field(
            alias="pointwiseNormalizedGapScore",
            description="Pointwise GAP normalized score. Score ranges from 0 to 1 and corresponds to GAP precision. See go/wa-cgap-to-pgap-migration to learn more.",
        ),
    ] = None
    """
    Pointwise GAP normalized score. Score ranges from 0 to 1 and corresponds to GAP precision. See go/wa-cgap-to-pgap-migration to learn more.
    """

    qbst_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qbstScore"),
        pydantic.Field(alias="qbstScore", description="QBST similarity of question and title."),
    ] = None
    """
    QBST similarity of question and title.
    """

    query_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="queryCount"),
        pydantic.Field(
            alias="queryCount", description="NavBoostFeature f_query_count for questions that are NavBoost queries."
        ),
    ] = None
    """
    NavBoostFeature f_query_count for questions that are NavBoost queries.
    """

    query_doc_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="queryDocCount"),
        pydantic.Field(
            alias="queryDocCount",
            description="NavBoostFeature f_query_doc_count for questions that are NavBoost queries.",
        ),
    ] = None
    """
    NavBoostFeature f_query_doc_count for questions that are NavBoost queries.
    """

    question: typing.Optional[str] = pydantic.Field(default=None)
    """
    Question from Related Questions SSTable or NavBoost.
    """

    question_title_similarity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="questionTitleSimilarity"),
        pydantic.Field(alias="questionTitleSimilarity"),
    ] = None
    question_type: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchQnaAnchorFeaturesQuestionType],
        FieldMetadata(alias="questionType"),
        pydantic.Field(alias="questionType"),
    ] = None
    start_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startMs"),
        pydantic.Field(
            alias="startMs", description="Start time in milliseconds relative to the beginning of the video."
        ),
    ] = None
    """
    Start time in milliseconds relative to the beginning of the video.
    """

    video_duration_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoDurationMs"),
        pydantic.Field(alias="videoDurationMs", description="Duration of the video."),
    ] = None
    """
    Duration of the video.
    """

    video_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoTitle"),
        pydantic.Field(alias="videoTitle", description="Video title."),
    ] = None
    """
    Video title.
    """

    webref_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webrefMid"),
        pydantic.Field(
            alias="webrefMid",
            description="Mid corresponding to the WebRef entity from the CDoc that was used to source the question.",
        ),
    ] = None
    """
    Mid corresponding to the WebRef entity from the CDoc that was used to source the question.
    """

    webref_topicality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="webrefTopicalityScore"),
        pydantic.Field(
            alias="webrefTopicalityScore",
            description="The WebRef entity topicality score. Learn more about this score at: http://go/topicality-score",
        ),
    ] = None
    """
    The WebRef entity topicality score. Learn more about this score at: http://go/topicality-score
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
