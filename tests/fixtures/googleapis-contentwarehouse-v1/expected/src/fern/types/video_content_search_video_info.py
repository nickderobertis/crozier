

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .indexing_ml_vertical_vertical_item import IndexingMlVerticalVerticalItem
from .pseudo_video_data import PseudoVideoData
from .quality_salient_terms_salient_term_set import QualitySalientTermsSalientTermSet
from .quality_webanswers_transcript_annotations import QualityWebanswersTranscriptAnnotations
from .repository_webref_webref_entities import RepositoryWebrefWebrefEntities
from .video_content_search_video_info_video_type import VideoContentSearchVideoInfoVideoType


class VideoContentSearchVideoInfo(UniversalBaseModel):
    """
    This message holds metadata and signals of one video. It is typically used for holding debug data in tables produced by offline pipelines related to video anchors. Please never populate this message into the search serving stack. Next ID: 31
    """

    amarna_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="amarnaDocid"),
        pydantic.Field(
            alias="amarnaDocid", description="A hash of the video bytes used as a key to Amarna's video_metadata table."
        ),
    ] = None
    """
    A hash of the video bytes used as a key to Amarna's video_metadata table.
    """

    asr_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="asrLanguage"),
        pydantic.Field(
            alias="asrLanguage",
            description="Language information, extracted from content_based_metadata.speech_properties.",
        ),
    ] = None
    """
    Language information, extracted from content_based_metadata.speech_properties.
    """

    craps_data: typing_extensions.Annotated[
        typing.Optional["QualityNavboostCrapsCrapsData"],
        FieldMetadata(alias="crapsData"),
        pydantic.Field(alias="crapsData", description="Craps data from the video cdoc."),
    ] = None
    """
    Craps data from the video cdoc.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Video description.
    """

    doc_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="docLanguage"),
        pydantic.Field(alias="docLanguage", description="Language information, extracted from DocProperties."),
    ] = None
    """
    Language information, extracted from DocProperties.
    """

    duration_ms: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="durationMs"),
        pydantic.Field(alias="durationMs", description="Video duration in ms."),
    ] = None
    """
    Video duration in ms.
    """

    has_asr: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasAsr"),
        pydantic.Field(
            alias="hasAsr", description="Whether or not automatic speech recognition has been generated for this video."
        ),
    ] = None
    """
    Whether or not automatic speech recognition has been generated for this video.
    """

    has_description_anchors: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasDescriptionAnchors"),
        pydantic.Field(alias="hasDescriptionAnchors", description="Whether or not the video has description anchors."),
    ] = None
    """
    Whether or not the video has description anchors.
    """

    is_safe: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSafe"),
        pydantic.Field(
            alias="isSafe",
            description="Convenience field that is false if any of the video's anchors have their is_safe field set to false.",
        ),
    ] = None
    """
    Convenience field that is false if any of the video's anchors have their is_safe field set to false.
    """

    is_watchpage: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isWatchpage"),
        pydantic.Field(alias="isWatchpage", description="Whether or not this is watchpage."),
    ] = None
    """
    Whether or not this is watchpage.
    """

    navqueries: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Navqueries for the video.
    """

    nsr: typing.Optional[float] = pydantic.Field(default=None)
    """
    NSR for the video page document.
    """

    num_views: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numViews"),
        pydantic.Field(alias="numViews", description="Number of views."),
    ] = None
    """
    Number of views.
    """

    pseudo_video_data: typing_extensions.Annotated[
        typing.Optional[PseudoVideoData],
        FieldMetadata(alias="pseudoVideoData"),
        pydantic.Field(
            alias="pseudoVideoData",
            description="ASR with timing info for each token copied from doc_videos.content_based_metadata.transcript_asr.",
        ),
    ] = None
    """
    ASR with timing info for each token copied from doc_videos.content_based_metadata.transcript_asr.
    """

    saft_doc: typing_extensions.Annotated[
        typing.Optional["NlpSaftDocument"],
        FieldMetadata(alias="saftDoc"),
        pydantic.Field(alias="saftDoc", description="The Saft document generated from the anchor labels."),
    ] = None
    """
    The Saft document generated from the anchor labels.
    """

    saft_transcript: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="saftTranscript"),
        pydantic.Field(alias="saftTranscript", description="The transcript used to generate the Saft doc."),
    ] = None
    """
    The transcript used to generate the Saft doc.
    """

    salient_term_set: typing_extensions.Annotated[
        typing.Optional[QualitySalientTermsSalientTermSet],
        FieldMetadata(alias="salientTermSet"),
        pydantic.Field(
            alias="salientTermSet",
            description="Salient term set from the document. This message contains a lot of data and dependencies, so sub-messages are disabled in model evaluation in scorer.",
        ),
    ] = None
    """
    Salient term set from the document. This message contains a lot of data and dependencies, so sub-messages are disabled in model evaluation in scorer.
    """

    subindexid: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The subindexid from the cdoc. Stored as an int to avoid a cyclical dependency. Should be convertible to CompositeDoc.SubIndexType.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Video title.
    """

    title_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="titleLanguage"),
        pydantic.Field(
            alias="titleLanguage",
            description="Video title language Language information, set automatically by the SAFT LangID.",
        ),
    ] = None
    """
    Video title language Language information, set automatically by the SAFT LangID.
    """

    transcript_annotations: typing_extensions.Annotated[
        typing.Optional[QualityWebanswersTranscriptAnnotations],
        FieldMetadata(alias="transcriptAnnotations"),
        pydantic.Field(
            alias="transcriptAnnotations",
            description="Transcript annotations that include information about the ASR including timing and entity mentions.",
        ),
    ] = None
    """
    Transcript annotations that include information about the ASR including timing and entity mentions.
    """

    unique_chrome_views: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="uniqueChromeViews"),
        pydantic.Field(alias="uniqueChromeViews", description="Number of unique visits in Chrome."),
    ] = None
    """
    Number of unique visits in Chrome.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Document url.
    """

    vertical_item: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingMlVerticalVerticalItem]],
        FieldMetadata(alias="verticalItem"),
        pydantic.Field(
            alias="verticalItem",
            description="Top petacat verticals of the video produced by indexing/ml/vertical, sorted in descending order by vertical confidence.",
        ),
    ] = None
    """
    Top petacat verticals of the video produced by indexing/ml/vertical, sorted in descending order by vertical confidence.
    """

    video_genre: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoGenre"),
        pydantic.Field(
            alias="videoGenre",
            description="Genre of the video from the page metadata. Concatenate all with a comma separator if there are multiple genres.",
        ),
    ] = None
    """
    Genre of the video from the page metadata. Concatenate all with a comma separator if there are multiple genres.
    """

    video_type: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoInfoVideoType],
        FieldMetadata(alias="videoType"),
        pydantic.Field(alias="videoType"),
    ] = None
    video_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoUrl"),
        pydantic.Field(
            alias="videoUrl",
            description="Video url. Note that VideoInfo::url is a page url that has this video, while this is a video file url.",
        ),
    ] = None
    """
    Video url. Note that VideoInfo::url is a page url that has this video, while this is a video file url.
    """

    webref_entities: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefWebrefEntities],
        FieldMetadata(alias="webrefEntities"),
        pydantic.Field(
            alias="webrefEntities",
            description="Represents a collection of entities returned by the WebRef service. This message contains a lot of data and dependencies, so sub-messages are disabled in model evaluation in scorer.",
        ),
    ] = None
    """
    Represents a collection of entities returned by the WebRef service. This message contains a lot of data and dependencies, so sub-messages are disabled in model evaluation in scorer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .quality_navboost_craps_craps_data import QualityNavboostCrapsCrapsData
from .nlp_saft_document import NlpSaftDocument

update_forward_refs(
    VideoContentSearchVideoInfo,
    NlpSaftDocument=NlpSaftDocument,
    QualityNavboostCrapsCrapsData=QualityNavboostCrapsCrapsData,
)
