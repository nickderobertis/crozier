

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .drishti_feature_set_data import DrishtiFeatureSetData
from .image_base_video_preview_metadata import ImageBaseVideoPreviewMetadata
from .image_data import ImageData
from .image_repository_amarna_cloud_speech_signals import ImageRepositoryAmarnaCloudSpeechSignals
from .image_repository_amarna_signals_blob import ImageRepositoryAmarnaSignalsBlob
from .image_repository_amarna_signals_blob_info import ImageRepositoryAmarnaSignalsBlobInfo
from .image_repository_api_itag_specific_metadata import ImageRepositoryApiItagSpecificMetadata
from .image_repository_file_truncation_info import ImageRepositoryFileTruncationInfo
from .image_repository_frame_perdocs import ImageRepositoryFramePerdocs
from .image_repository_s3lang_id_signals import ImageRepositoryS3LangIdSignals
from .image_repository_unwanted_content import ImageRepositoryUnwantedContent
from .image_repository_venom_processing_info import ImageRepositoryVenomProcessingInfo
from .image_repository_video_previews_video_preview import ImageRepositoryVideoPreviewsVideoPreview
from .image_repository_youtube_processing_filter import ImageRepositoryYoutubeProcessingFilter
from .indexing_speech_speech_properties_proto import IndexingSpeechSpeechPropertiesProto
from .pseudo_video_data import PseudoVideoData
from .quality_webanswers_video_transcript_annotations import QualityWebanswersVideoTranscriptAnnotations
from .safesearch_video_content_signals import SafesearchVideoContentSignals
from .video_content_search_video_anchor_sets import VideoContentSearchVideoAnchorSets
from .video_crawl_video_inline_playback_metadata import VideoCrawlVideoInlinePlaybackMetadata
from .video_legos_legos_annotations_sets import VideoLegosLegosAnnotationsSets
from .video_media_info import VideoMediaInfo
from .video_pipeline_viper_thumbnailer_column_data import VideoPipelineViperThumbnailerColumnData
from .video_pipeline_viper_vsi_column_data import VideoPipelineViperVsiColumnData
from .video_storage_loudness_data import VideoStorageLoudnessData
from .video_thumbnails_thumbnail_score import VideoThumbnailsThumbnailScore
from .video_timedtext_s4ali_results import VideoTimedtextS4AliResults


class ImageRepositoryContentBasedVideoMetadata(UniversalBaseModel):
    """
    Next Tag: 51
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

    ares_classification_request_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aresClassificationRequestTimestamp"),
        pydantic.Field(
            alias="aresClassificationRequestTimestamp",
            description="Timestamp of the last successful Ares classification request.",
        ),
    ] = None
    """
    Timestamp of the last successful Ares classification request.
    """

    audio_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="audioOnly"),
        pydantic.Field(
            alias="audioOnly",
            description="Both audio- and audio-video-files are treated as videos during indexing (whether they share a container format, like .mp4, or not, like .mp3). This bool indicates that there's no video track, just an audio track.",
        ),
    ] = None
    """
    Both audio- and audio-video-files are treated as videos during indexing (whether they share a container format, like .mp4, or not, like .mp3). This bool indicates that there's no video track, just an audio track.
    """

    cloud_speech_signals: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryAmarnaCloudSpeechSignals],
        FieldMetadata(alias="cloudSpeechSignals"),
        pydantic.Field(alias="cloudSpeechSignals", description="Transcript generated from Cloud Speech API"),
    ] = None
    """
    Transcript generated from Cloud Speech API
    """

    feature_set_data: typing_extensions.Annotated[
        typing.Optional[DrishtiFeatureSetData],
        FieldMetadata(alias="featureSetData"),
        pydantic.Field(
            alias="featureSetData",
            description='Video Understanding Golden features. (go/amarna-video-signals#golden-signals) Note: Golden6 features (names matching "video_*") are DEPRECATED. Please migrate to Golden7 ("VideoFeatures.*"). For more context, see go/golden7/migrating-from-golden6 and go/amarna-golden-feature-tracker. Signals popluated in Raffia cdoc.doc_videos are configured in cs/symbol:AMARNA_EXPORTED_GOLDEN7_FEATURES.',
        ),
    ] = None
    """
    Video Understanding Golden features. (go/amarna-video-signals#golden-signals) Note: Golden6 features (names matching "video_*") are DEPRECATED. Please migrate to Golden7 ("VideoFeatures.*"). For more context, see go/golden7/migrating-from-golden6 and go/amarna-golden-feature-tracker. Signals popluated in Raffia cdoc.doc_videos are configured in cs/symbol:AMARNA_EXPORTED_GOLDEN7_FEATURES.
    """

    golden7soapbox_summary: typing_extensions.Annotated[
        typing.Optional[DrishtiFeatureSetData],
        FieldMetadata(alias="golden7SoapboxSummary"),
        pydantic.Field(
            alias="golden7SoapboxSummary", description="Golden7 video-level people features. (go/ypf-video-features)"
        ),
    ] = None
    """
    Golden7 video-level people features. (go/ypf-video-features)
    """

    golden7soapbox_tracks_blob_info: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryAmarnaSignalsBlobInfo],
        FieldMetadata(alias="golden7SoapboxTracksBlobInfo"),
        pydantic.Field(
            alias="golden7SoapboxTracksBlobInfo",
            description="Information on frame-level people feature blob. (go/vpf-frame-features)",
        ),
    ] = None
    """
    Information on frame-level people feature blob. (go/vpf-frame-features)
    """

    inline_playback: typing_extensions.Annotated[
        typing.Optional[VideoCrawlVideoInlinePlaybackMetadata],
        FieldMetadata(alias="inlinePlayback"),
        pydantic.Field(
            alias="inlinePlayback",
            description="Metadata related to Inline playback on the Interest Feed. This field is filled by Hamilton.",
        ),
    ] = None
    """
    Metadata related to Inline playback on the Interest Feed. This field is filled by Hamilton.
    """

    language_identification: typing_extensions.Annotated[
        typing.Optional[VideoTimedtextS4AliResults],
        FieldMetadata(alias="languageIdentification"),
        pydantic.Field(alias="languageIdentification"),
    ] = None
    legos_annotation_data: typing_extensions.Annotated[
        typing.Optional[VideoLegosLegosAnnotationsSets],
        FieldMetadata(alias="legosAnnotationData"),
        pydantic.Field(alias="legosAnnotationData", description="Legos results"),
    ] = None
    """
    Legos results
    """

    lms_preview_frame_perdocs: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFramePerdocs],
        FieldMetadata(alias="lmsPreviewFramePerdocs"),
        pydantic.Field(
            alias="lmsPreviewFramePerdocs",
            description="LMS preview frame perdocs. Timestamps of the frame perdocs are from the original video, not from the preview.",
        ),
    ] = None
    """
    LMS preview frame perdocs. Timestamps of the frame perdocs are from the original video, not from the preview.
    """

    loudness_data: typing_extensions.Annotated[
        typing.Optional[VideoStorageLoudnessData],
        FieldMetadata(alias="loudnessData"),
        pydantic.Field(
            alias="loudnessData",
            description="When Transcode itag 140 is requested, MediaAnalyzer (as the part of Viper graph) generates audio info including loudness_data, which is then published to Streamer. For Audio news client, we extract this loudness data from Streamer to this field.",
        ),
    ] = None
    """
    When Transcode itag 140 is requested, MediaAnalyzer (as the part of Viper graph) generates audio info including loudness_data, which is then published to Streamer. For Audio news client, we extract this loudness data from Streamer to this field.
    """

    media_info: typing_extensions.Annotated[
        typing.Optional[VideoMediaInfo],
        FieldMetadata(alias="mediaInfo"),
        pydantic.Field(
            alias="mediaInfo",
            description="Information about the media file, such as duration, resolution, and detail about each audio/video stream. Note that it contains no PII.",
        ),
    ] = None
    """
    Information about the media file, such as duration, resolution, and detail about each audio/video stream. Note that it contains no PII.
    """

    multi_thumbnails_frame_perdocs: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFramePerdocs],
        FieldMetadata(alias="multiThumbnailsFramePerdocs"),
        pydantic.Field(
            alias="multiThumbnailsFramePerdocs",
            description="multi_thumbnails_frame_perdocs contains perdocs(go/vss-signals#perdoc) for all frame thumbnails generated by multiple frames per minutes. See more details in go/multiple-thumbnails-per-minutes.",
        ),
    ] = None
    """
    multi_thumbnails_frame_perdocs contains perdocs(go/vss-signals#perdoc) for all frame thumbnails generated by multiple frames per minutes. See more details in go/multiple-thumbnails-per-minutes.
    """

    representative_frame_data: typing_extensions.Annotated[
        typing.Optional[ImageData],
        FieldMetadata(alias="representativeFrameData"),
        pydantic.Field(alias="representativeFrameData"),
    ] = None
    s3asr: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryAmarnaCloudSpeechSignals],
        FieldMetadata(alias="s3Asr"),
        pydantic.Field(
            alias="s3Asr",
            description="Trnascript generated through AMARNA_CLOUD_SPEECH asset in Venom. Note that AMARNA_CLOUD_SPEECH uses S3 as the speech engine backend, similar to YT caption's SPEECH_RECOGNIZER asset. However, they may use different S3 models.",
        ),
    ] = None
    """
    Trnascript generated through AMARNA_CLOUD_SPEECH asset in Venom. Note that AMARNA_CLOUD_SPEECH uses S3 as the speech engine backend, similar to YT caption's SPEECH_RECOGNIZER asset. However, they may use different S3 models.
    """

    s3language_identification: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryS3LangIdSignals],
        FieldMetadata(alias="s3LanguageIdentification"),
        pydantic.Field(alias="s3LanguageIdentification"),
    ] = None
    safesearch_video_content_signals: typing_extensions.Annotated[
        typing.Optional[SafesearchVideoContentSignals],
        FieldMetadata(alias="safesearchVideoContentSignals"),
        pydantic.Field(
            alias="safesearchVideoContentSignals",
            description="Contains SafeSearch video classification outputs which are vertical_name/float pairs.",
        ),
    ] = None
    """
    Contains SafeSearch video classification outputs which are vertical_name/float pairs.
    """

    search_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="searchDocid"),
        pydantic.Field(alias="searchDocid", description="64 bit docid used for retrieving video previews."),
    ] = None
    """
    64 bit docid used for retrieving video previews.
    """

    signals_blob: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryAmarnaSignalsBlob],
        FieldMetadata(alias="signalsBlob"),
        pydantic.Field(
            alias="signalsBlob",
            description="Amarna signals blob that contains large-size signals like VCA frame-level signals.",
        ),
    ] = None
    """
    Amarna signals blob that contains large-size signals like VCA frame-level signals.
    """

    signals_blob_info: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryAmarnaSignalsBlobInfo],
        FieldMetadata(alias="signalsBlobInfo"),
        pydantic.Field(alias="signalsBlobInfo", description="Information for the amarna signals blob."),
    ] = None
    """
    Information for the amarna signals blob.
    """

    speech_properties: typing_extensions.Annotated[
        typing.Optional[IndexingSpeechSpeechPropertiesProto],
        FieldMetadata(alias="speechProperties"),
        pydantic.Field(alias="speechProperties"),
    ] = None
    thumbnail_quality_score: typing_extensions.Annotated[
        typing.Optional[VideoThumbnailsThumbnailScore],
        FieldMetadata(alias="thumbnailQualityScore"),
        pydantic.Field(
            alias="thumbnailQualityScore",
            description="Thumbnail quality score predict how visual pleasing a thumbnail is, based on the model trained with deep neural networks.(go/thumb_features_dd) Note the signal currently only available for Youtube videos.",
        ),
    ] = None
    """
    Thumbnail quality score predict how visual pleasing a thumbnail is, based on the model trained with deep neural networks.(go/thumb_features_dd) Note the signal currently only available for Youtube videos.
    """

    thumbnailer_data: typing_extensions.Annotated[
        typing.Optional[VideoPipelineViperThumbnailerColumnData],
        FieldMetadata(alias="thumbnailerData"),
        pydantic.Field(alias="thumbnailerData"),
    ] = None
    transcode_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryApiItagSpecificMetadata]],
        FieldMetadata(alias="transcodeMetadata"),
        pydantic.Field(alias="transcodeMetadata", description="Metadata about each transcode requested."),
    ] = None
    """
    Metadata about each transcode requested.
    """

    transcript_asr: typing_extensions.Annotated[
        typing.Optional[PseudoVideoData],
        FieldMetadata(alias="transcriptAsr"),
        pydantic.Field(
            alias="transcriptAsr",
            description="Speech related metadata The transcript_asr field is generated from the YT caption's SPEECH_RECOGNIZER asset.",
        ),
    ] = None
    """
    Speech related metadata The transcript_asr field is generated from the YT caption's SPEECH_RECOGNIZER asset.
    """

    truncation_info: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFileTruncationInfo],
        FieldMetadata(alias="truncationInfo"),
        pydantic.Field(alias="truncationInfo", description="Data about whether or not the video was truncated."),
    ] = None
    """
    Data about whether or not the video was truncated.
    """

    unwanted_content: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryUnwantedContent],
        FieldMetadata(alias="unwantedContent"),
        pydantic.Field(
            alias="unwantedContent",
            description="If set, video has been deleted using the deletion service (MediaDeletionService).",
        ),
    ] = None
    """
    If set, video has been deleted using the deletion service (MediaDeletionService).
    """

    venom_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="venomId"),
        pydantic.Field(
            alias="venomId",
            description="The video id in the venom pipeline for STAMP purposes. DEPRECATED: Use transcode_metadata or venom_processing_info instead, which includes the ID and contains information for all clients.",
        ),
    ] = None
    """
    The video id in the venom pipeline for STAMP purposes. DEPRECATED: Use transcode_metadata or venom_processing_info instead, which includes the ID and contains information for all clients.
    """

    venom_processing_info: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryVenomProcessingInfo],
        FieldMetadata(alias="venomProcessingInfo"),
        pydantic.Field(
            alias="venomProcessingInfo",
            description="Information about the video's status in Venom, including IDs and processing times.",
        ),
    ] = None
    """
    Information about the video's status in Venom, including IDs and processing times.
    """

    video_anchor_set: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoAnchorSets],
        FieldMetadata(alias="videoAnchorSet"),
        pydantic.Field(
            alias="videoAnchorSet",
            description="Video anchor sets hold set of anchors with multiple anchor types and sequence of VideoAnchor which contains metadata about the anchor, such as thumbnail, perdoc data.",
        ),
    ] = None
    """
    Video anchor sets hold set of anchors with multiple anchor types and sequence of VideoAnchor which contains metadata about the anchor, such as thumbnail, perdoc data.
    """

    video_duration_sec: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoDurationSec"),
        pydantic.Field(
            alias="videoDurationSec",
            description="Set from the video header if truncated, or is the verified length if completely crawled.",
        ),
    ] = None
    """
    Set from the video header if truncated, or is the verified length if completely crawled.
    """

    video_porn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoPornScore"),
        pydantic.Field(
            alias="videoPornScore",
            description='The video porn confidence score extracted from Whisper featureSet: "video_labels:whisper_v3", with CR2 label: "/cr2/1".',
        ),
    ] = None
    """
    The video porn confidence score extracted from Whisper featureSet: "video_labels:whisper_v3", with CR2 label: "/cr2/1".
    """

    video_porn_score_v4: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoPornScoreV4"),
        pydantic.Field(
            alias="videoPornScoreV4",
            description='The video porn confidence score extracted from WhisperV4 featureSet: "VideoFeatures.whisper_v4_labels", with CR2 label: "/tns/porn".',
        ),
    ] = None
    """
    The video porn confidence score extracted from WhisperV4 featureSet: "VideoFeatures.whisper_v4_labels", with CR2 label: "/tns/porn".
    """

    video_preview_bytes: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryVideoPreviewsVideoPreview]],
        FieldMetadata(alias="videoPreviewBytes"),
        pydantic.Field(
            alias="videoPreviewBytes",
            description="video_preview_bytes is only exported as virtual dataset by IE VideoUnderstanding and should not be persisted. It will be used by downstream IE functions to push for serving.",
        ),
    ] = None
    """
    video_preview_bytes is only exported as virtual dataset by IE VideoUnderstanding and should not be persisted. It will be used by downstream IE functions to push for serving.
    """

    video_previews: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageBaseVideoPreviewMetadata]],
        FieldMetadata(alias="videoPreviews"),
        pydantic.Field(
            alias="videoPreviews",
            description="video_previews contain the preview metadata but no bytes. It exits for IE and non-IE cases.",
        ),
    ] = None
    """
    video_previews contain the preview metadata but no bytes. It exits for IE and non-IE cases.
    """

    video_stream_info: typing_extensions.Annotated[
        typing.Optional[VideoPipelineViperVsiColumnData],
        FieldMetadata(alias="videoStreamInfo"),
        pydantic.Field(alias="videoStreamInfo", description="Deprecated, please use media_info."),
    ] = None
    """
    Deprecated, please use media_info.
    """

    video_transcript_annotations: typing_extensions.Annotated[
        typing.Optional[QualityWebanswersVideoTranscriptAnnotations],
        FieldMetadata(alias="videoTranscriptAnnotations"),
        pydantic.Field(
            alias="videoTranscriptAnnotations",
            description="VideoTranscriptAnnotations holds sentence segmented text and timing information to be used for VideoAnswers (go/video-answers). Note that only punctuated_transcript, timing_info, and lang field are filled, and other fields will be filled in the later stage.",
        ),
    ] = None
    """
    VideoTranscriptAnnotations holds sentence segmented text and timing information to be used for VideoAnswers (go/video-answers). Note that only punctuated_transcript, timing_info, and lang field are filled, and other fields will be filled in the later stage.
    """

    youtube_processing_filter: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryYoutubeProcessingFilter],
        FieldMetadata(alias="youtubeProcessingFilter"),
        pydantic.Field(
            alias="youtubeProcessingFilter",
            description="Contains lists of reasons why YT videos were filtered from specific processing.",
        ),
    ] = None
    """
    Contains lists of reasons why YT videos were filtered from specific processing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ImageRepositoryContentBasedVideoMetadata)
