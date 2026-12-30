

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_list_anchor_set_features_list_anchor_source import (
    VideoContentSearchListAnchorSetFeaturesListAnchorSource,
)
from .video_content_search_metric_stats import VideoContentSearchMetricStats


class VideoContentSearchListAnchorSetFeatures(UniversalBaseModel):
    """
    Cluster-level Metadata about list anchors. Next id: 15.
    """

    aggregated_span_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aggregatedSpanText"),
        pydantic.Field(
            alias="aggregatedSpanText",
            description="The following fields are used for description span anchors, The aggregated span token texts over all the span candidates of the anchor set.",
        ),
    ] = None
    """
    The following fields are used for description span anchors, The aggregated span token texts over all the span candidates of the anchor set.
    """

    anchor_set_span_score_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="anchorSetSpanScoreStats"),
        pydantic.Field(
            alias="anchorSetSpanScoreStats",
            description="A summary of the span scores over the anchor set. This summary is calculated over the aggregation of the individual token spans belonging to the span candidates of anchors.",
        ),
    ] = None
    """
    A summary of the span scores over the anchor set. This summary is calculated over the aggregation of the individual token spans belonging to the span candidates of anchors.
    """

    babel_match_score_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="babelMatchScoreStats"),
        pydantic.Field(
            alias="babelMatchScoreStats",
            description="Median, average and standard deviation of babel_match_score among anchors in the same VideoAnchors cluster.",
        ),
    ] = None
    """
    Median, average and standard deviation of babel_match_score among anchors in the same VideoAnchors cluster.
    """

    context_token_count_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="contextTokenCountStats"),
        pydantic.Field(
            alias="contextTokenCountStats", description="A summary of the context token counts over the anchor set."
        ),
    ] = None
    """
    A summary of the context token counts over the anchor set.
    """

    duration_span_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="durationSpanRatio"),
        pydantic.Field(
            alias="durationSpanRatio",
            description="The ratio of anchors timespan duration over the total duration of the video. Anchors timespan duration is defined as the time span from the first anchor to the last anchor in VideoAnchors.",
        ),
    ] = None
    """
    The ratio of anchors timespan duration over the total duration of the video. Anchors timespan duration is defined as the time span from the first anchor to the last anchor in VideoAnchors.
    """

    duration_to_predicted_time_ms_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="durationToPredictedTimeMsStats"),
        pydantic.Field(
            alias="durationToPredictedTimeMsStats",
            description="Median, average and standard deviation of duration_to_predicted_time_ms among anchors in the same VideoAnchors cluster.",
        ),
    ] = None
    """
    Median, average and standard deviation of duration_to_predicted_time_ms among anchors in the same VideoAnchors cluster.
    """

    list_anchor_source: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchListAnchorSetFeaturesListAnchorSource],
        FieldMetadata(alias="listAnchorSource"),
        pydantic.Field(
            alias="listAnchorSource", description="The source of anchors extracted from the video descriptions."
        ),
    ] = None
    """
    The source of anchors extracted from the video descriptions.
    """

    list_description_items_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="listDescriptionItemsSize"),
        pydantic.Field(
            alias="listDescriptionItemsSize",
            description="The total number of list items mentioned in the video description. Not all these list items are necessarily found as list anchors.",
        ),
    ] = None
    """
    The total number of list items mentioned in the video description. Not all these list items are necessarily found as list anchors.
    """

    matched_list_description_anchors_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="matchedListDescriptionAnchorsRatio"),
        pydantic.Field(
            alias="matchedListDescriptionAnchorsRatio",
            description="The number of matched anchors in the list anchors over the total number of post-filtering list items in the video description, i.e. matched_list_description_anchors_ratio = matched_list_description_anchors_size / post_filtering_list_description_items_size.",
        ),
    ] = None
    """
    The number of matched anchors in the list anchors over the total number of post-filtering list items in the video description, i.e. matched_list_description_anchors_ratio = matched_list_description_anchors_size / post_filtering_list_description_items_size.
    """

    matched_list_description_anchors_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="matchedListDescriptionAnchorsSize"),
        pydantic.Field(
            alias="matchedListDescriptionAnchorsSize",
            description="The number of matched list anchors found in the ASR. The matched list anchors are a subset of the post-filtering list items in the video description, and as such matched_list_description_anchors_size <= post_filtering_list_description_items_size.",
        ),
    ] = None
    """
    The number of matched list anchors found in the ASR. The matched list anchors are a subset of the post-filtering list items in the video description, and as such matched_list_description_anchors_size <= post_filtering_list_description_items_size.
    """

    post_filtering_list_description_items_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="postFilteringListDescriptionItemsSize"),
        pydantic.Field(
            alias="postFilteringListDescriptionItemsSize",
            description="The total number of list items in the video description that are actually considered for matching. This is a subset of list items in the video description that passed filterings such as language filtering, i.e. post_filtering_list_description_items_size <= list_description_items_size",
        ),
    ] = None
    """
    The total number of list items in the video description that are actually considered for matching. This is a subset of list items in the video description that passed filterings such as language filtering, i.e. post_filtering_list_description_items_size <= list_description_items_size
    """

    pretrigger_score_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="pretriggerScoreStats"),
        pydantic.Field(
            alias="pretriggerScoreStats",
            description="Median, average and standard deviation of pretrigger_score among anchors in the same cluster.",
        ),
    ] = None
    """
    Median, average and standard deviation of pretrigger_score among anchors in the same cluster.
    """

    span_token_count_ratio_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="spanTokenCountRatioStats"),
        pydantic.Field(
            alias="spanTokenCountRatioStats",
            description="A summary of the span token count ratios over the anchor set.",
        ),
    ] = None
    """
    A summary of the span token count ratios over the anchor set.
    """

    span_token_count_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="spanTokenCountStats"),
        pydantic.Field(
            alias="spanTokenCountStats", description="A summary of the span token counts over the anchor set."
        ),
    ] = None
    """
    A summary of the span token counts over the anchor set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
