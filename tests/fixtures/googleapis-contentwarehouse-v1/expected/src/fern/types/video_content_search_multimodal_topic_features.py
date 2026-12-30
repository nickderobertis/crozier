

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_frame_similarity_interval import VideoContentSearchFrameSimilarityInterval
from .video_content_search_generative_topic_prediction_features import (
    VideoContentSearchGenerativeTopicPredictionFeatures,
)
from .video_content_search_multimodal_topic_features_video_query_source import (
    VideoContentSearchMultimodalTopicFeaturesVideoQuerySource,
)
from .video_content_search_navboost_anchor_features import VideoContentSearchNavboostAnchorFeatures


class VideoContentSearchMultimodalTopicFeatures(UniversalBaseModel):
    """
    Multimodal features for a single generated topic. Next ID: 8
    """

    frame_similarity_interval: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchFrameSimilarityInterval]],
        FieldMetadata(alias="frameSimilarityInterval"),
        pydantic.Field(
            alias="frameSimilarityInterval",
            description="The list of frame sequence similarities to this topic. The list of frames are picked to be around the topic timestamp. The set of frames selected are thresholded at a value to ensure the selected frame intervals are similar to the query.",
        ),
    ] = None
    """
    The list of frame sequence similarities to this topic. The list of frames are picked to be around the topic timestamp. The set of frames selected are thresholded at a value to ensure the selected frame intervals are similar to the query.
    """

    generative_topic_prediction_features: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchGenerativeTopicPredictionFeatures]],
        FieldMetadata(alias="generativeTopicPredictionFeatures"),
        pydantic.Field(
            alias="generativeTopicPredictionFeatures",
            description="The inference results from the prediction services that generate the topics.",
        ),
    ] = None
    """
    The inference results from the prediction services that generate the topics.
    """

    navboost_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchNavboostAnchorFeatures],
        FieldMetadata(alias="navboostAnchorFeatures"),
        pydantic.Field(
            alias="navboostAnchorFeatures",
            description="Features related to queries generated using document navboost data with timed anchors. Only populated if the query was generated using this approach.",
        ),
    ] = None
    """
    Features related to queries generated using document navboost data with timed anchors. Only populated if the query was generated using this approach.
    """

    topic: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text of the generated topic.
    """

    topic_end_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="topicEndMs"),
        pydantic.Field(alias="topicEndMs", description="End time of the topic."),
    ] = None
    """
    End time of the topic.
    """

    topic_start_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="topicStartMs"),
        pydantic.Field(alias="topicStartMs", description="Start time of the topic."),
    ] = None
    """
    Start time of the topic.
    """

    video_query_source: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMultimodalTopicFeaturesVideoQuerySource],
        FieldMetadata(alias="videoQuerySource"),
        pydantic.Field(alias="videoQuerySource", description="How the query was generated."),
    ] = None
    """
    How the query was generated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
