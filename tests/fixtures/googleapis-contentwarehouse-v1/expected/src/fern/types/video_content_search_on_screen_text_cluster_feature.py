

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_metric_stats import VideoContentSearchMetricStats
from .video_content_search_ocr_asr_set_feature import VideoContentSearchOcrAsrSetFeature


class VideoContentSearchOnScreenTextClusterFeature(UniversalBaseModel):
    """
    Features for the set of OnScreenText.
    """

    average_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageConfidence"),
        pydantic.Field(alias="averageConfidence", description="Average confidence."),
    ] = None
    """
    Average confidence.
    """

    average_duration_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageDurationRatio"),
        pydantic.Field(alias="averageDurationRatio"),
    ] = None
    average_horizontal_position: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageHorizontalPosition"),
        pydantic.Field(alias="averageHorizontalPosition"),
    ] = None
    average_ocr_text_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageOcrTextLength"),
        pydantic.Field(
            alias="averageOcrTextLength",
            description="Deprecated. Please use ocr_text_length_stats.median instead. The average length of anchor labels. average_ocr_text_length is deprecated, because now ocr_text_length_stats has a field for holding the same value.",
        ),
    ] = None
    """
    Deprecated. Please use ocr_text_length_stats.median instead. The average length of anchor labels. average_ocr_text_length is deprecated, because now ocr_text_length_stats has a field for holding the same value.
    """

    average_of_average_text_height_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageOfAverageTextHeightRatio"),
        pydantic.Field(
            alias="averageOfAverageTextHeightRatio",
            description="Deprecated. Please use text_height_ratio_stats.mean instead. Average value of text height ratio (over image height), which is taken average over the same text. average_of_average_text_height_ratio is deprecated, because now text_height_ratio_stats has a field for keeping the same value.",
        ),
    ] = None
    """
    Deprecated. Please use text_height_ratio_stats.mean instead. Average value of text height ratio (over image height), which is taken average over the same text. average_of_average_text_height_ratio is deprecated, because now text_height_ratio_stats has a field for keeping the same value.
    """

    average_vertical_position: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageVerticalPosition"),
        pydantic.Field(alias="averageVerticalPosition", description="Average of label center position."),
    ] = None
    """
    Average of label center position.
    """

    cluster_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="clusterRatio"),
        pydantic.Field(
            alias="clusterRatio",
            description="The number of anchors in the cluster over the number of anchors in the video.",
        ),
    ] = None
    """
    The number of anchors in the cluster over the number of anchors in the video.
    """

    cluster_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clusterSize"),
        pydantic.Field(alias="clusterSize", description="The number of anchors in the cluster."),
    ] = None
    """
    The number of anchors in the cluster.
    """

    counting_number_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="countingNumberRatio"),
        pydantic.Field(
            alias="countingNumberRatio",
            description="The number of anchors that had a counting number over the number of anchors in total.",
        ),
    ] = None
    """
    The number of anchors that had a counting number over the number of anchors in total.
    """

    duration_ms_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="durationMsStats"),
        pydantic.Field(
            alias="durationMsStats",
            description="Median, average and standard deviation of duration_ms among anchors in the same cluster.",
        ),
    ] = None
    """
    Median, average and standard deviation of duration_ms among anchors in the same cluster.
    """

    frame_size_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="frameSizeRatio"),
        pydantic.Field(alias="frameSizeRatio", description="Frame size ratio over total frames in video."),
    ] = None
    """
    Frame size ratio over total frames in video.
    """

    log_ocr_text_length_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="logOcrTextLengthStats"),
        pydantic.Field(
            alias="logOcrTextLengthStats",
            description="Average and standard deviation of logarithm of the length of labels among anchors in the same cluster.",
        ),
    ] = None
    """
    Average and standard deviation of logarithm of the length of labels among anchors in the same cluster.
    """

    log_text_height_ratio_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="logTextHeightRatioStats"),
        pydantic.Field(
            alias="logTextHeightRatioStats",
            description="Average and standard deviation of log(average_text_height_ratio) among anchors in the same cluster.",
        ),
    ] = None
    """
    Average and standard deviation of log(average_text_height_ratio) among anchors in the same cluster.
    """

    logp1000duration_ms_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="logp1000DurationMsStats"),
        pydantic.Field(
            alias="logp1000DurationMsStats",
            description="Average and standard deviation of log(1000 + duration_ms) among anchors in the same cluster. Since duration_ms can be zero, 1000 is added before applying logarithm.",
        ),
    ] = None
    """
    Average and standard deviation of log(1000 + duration_ms) among anchors in the same cluster. Since duration_ms can be zero, 1000 is added before applying logarithm.
    """

    max_video_duration_ratio_between_anchors: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxVideoDurationRatioBetweenAnchors"),
        pydantic.Field(
            alias="maxVideoDurationRatioBetweenAnchors",
            description="The maximum ratio of duration between two consecutive anchors to video duration. This is calculated after all anchor filtering has been completed.",
        ),
    ] = None
    """
    The maximum ratio of duration between two consecutive anchors to video duration. This is calculated after all anchor filtering has been completed.
    """

    maximum_duration_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maximumDurationRatio"),
        pydantic.Field(
            alias="maximumDurationRatio", description="Stats for ratio of frame time intervals, over total video time."
        ),
    ] = None
    """
    Stats for ratio of frame time intervals, over total video time.
    """

    median_clustering_distance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="medianClusteringDistance"),
        pydantic.Field(
            alias="medianClusteringDistance",
            description="The median cluster distance for the anchors in the cluster. The way the distance is calculated will vary depending on the clustering method.",
        ),
    ] = None
    """
    The median cluster distance for the anchors in the cluster. The way the distance is calculated will vary depending on the clustering method.
    """

    median_duration_ratio: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="medianDurationRatio"), pydantic.Field(alias="medianDurationRatio")
    ] = None
    median_of_average_text_height_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="medianOfAverageTextHeightRatio"),
        pydantic.Field(
            alias="medianOfAverageTextHeightRatio",
            description="Deprecated. Please use text_height_ratio_stats.median instead. Median value of text height ratio (over image height), which is taken average over the same text. median_of_average_text_height_ratio is deprecated, because now text_height_ratio_stats has a field for keeping the same value.",
        ),
    ] = None
    """
    Deprecated. Please use text_height_ratio_stats.median instead. Median value of text height ratio (over image height), which is taken average over the same text. median_of_average_text_height_ratio is deprecated, because now text_height_ratio_stats has a field for keeping the same value.
    """

    ocr_asr_feature: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchOcrAsrSetFeature],
        FieldMetadata(alias="ocrAsrFeature"),
        pydantic.Field(alias="ocrAsrFeature", description="Features for the overlap between OCR and ASR."),
    ] = None
    """
    Features for the overlap between OCR and ASR.
    """

    ocr_text_length_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="ocrTextLengthStats"),
        pydantic.Field(
            alias="ocrTextLengthStats",
            description="Median, average and standard deviation of the length of labels among anchors in the same cluster.",
        ),
    ] = None
    """
    Median, average and standard deviation of the length of labels among anchors in the same cluster.
    """

    stddev_duration_ratio: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="stddevDurationRatio"), pydantic.Field(alias="stddevDurationRatio")
    ] = None
    text_height_ratio_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="textHeightRatioStats"),
        pydantic.Field(
            alias="textHeightRatioStats",
            description="Median, average and standard deviation of average_text_height_ratio among anchors in the same cluster.",
        ),
    ] = None
    """
    Median, average and standard deviation of average_text_height_ratio among anchors in the same cluster.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
