

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_metric_stats import VideoContentSearchMetricStats


class VideoContentSearchListTrainingDataSetFeatures(UniversalBaseModel):
    """
    Cluster-level metadata about the description anchors used as list items to build training data for list anchors.
    """

    edit_distance_ratio_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="editDistanceRatioStats"),
        pydantic.Field(
            alias="editDistanceRatioStats",
            description="Summary of the edit_distance_ratios of the description spans from their best matched description anchor texts.",
        ),
    ] = None
    """
    Summary of the edit_distance_ratios of the description spans from their best matched description anchor texts.
    """

    edit_distance_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="editDistanceStats"),
        pydantic.Field(
            alias="editDistanceStats",
            description="Summary of the edit_distances of the description spans from their best matched description anchor texts.",
        ),
    ] = None
    """
    Summary of the edit_distances of the description spans from their best matched description anchor texts.
    """

    matched_description_anchors_timegap_stats: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMetricStats],
        FieldMetadata(alias="matchedDescriptionAnchorsTimegapStats"),
        pydantic.Field(
            alias="matchedDescriptionAnchorsTimegapStats",
            description="Median, average and standard deviation of time gaps of when the description anchors is annotated to appear in the video (description_anchor_time_ms) from when they are matched in the ASR as the list description anchors.",
        ),
    ] = None
    """
    Median, average and standard deviation of time gaps of when the description anchors is annotated to appear in the video (description_anchor_time_ms) from when they are matched in the ASR as the list description anchors.
    """

    num_description_anchors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numDescriptionAnchors"),
        pydantic.Field(
            alias="numDescriptionAnchors", description="Number of description anchors in the description of this video."
        ),
    ] = None
    """
    Number of description anchors in the description of this video.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
