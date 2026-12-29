

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_frame_similarity_interval import VideoContentSearchFrameSimilarityInterval
from .video_content_search_qbst_terms_overlap_features import VideoContentSearchQbstTermsOverlapFeatures
from .video_content_search_rank_embed_nearest_neighbors_features import (
    VideoContentSearchRankEmbedNearestNeighborsFeatures,
)
from .video_content_search_saft_entity_info import VideoContentSearchSaftEntityInfo


class VideoContentSearchMultimodalTopicTrainingFeatures(UniversalBaseModel):
    """
    Multimodal features for a single generated topic used to build training data.
    """

    max_frame_similarity_interval: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchFrameSimilarityInterval],
        FieldMetadata(alias="maxFrameSimilarityInterval"),
        pydantic.Field(
            alias="maxFrameSimilarityInterval",
            description="The similarity info for the frame with maximum similarity to the topic in its visual interval. The repeated similarity field in this proto has a single value corresponding to the maximum similarity. This similarity score is used to filter and pick the training data examples.",
        ),
    ] = None
    """
    The similarity info for the frame with maximum similarity to the topic in its visual interval. The repeated similarity field in this proto has a single value corresponding to the maximum similarity. This similarity score is used to filter and pick the training data examples.
    """

    normalized_topic: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedTopic"),
        pydantic.Field(
            alias="normalizedTopic",
            description="The topic/query normalized for Navboost and QBST lookups as well as fetching of the Rankembed nearest neighbors.",
        ),
    ] = None
    """
    The topic/query normalized for Navboost and QBST lookups as well as fetching of the Rankembed nearest neighbors.
    """

    qbst_terms_overlap_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchQbstTermsOverlapFeatures],
        FieldMetadata(alias="qbstTermsOverlapFeatures"),
        pydantic.Field(
            alias="qbstTermsOverlapFeatures", description="QBST terms overlap features for a candidate query."
        ),
    ] = None
    """
    QBST terms overlap features for a candidate query.
    """

    rankembed_nearest_neighbors_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchRankEmbedNearestNeighborsFeatures],
        FieldMetadata(alias="rankembedNearestNeighborsFeatures"),
        pydantic.Field(
            alias="rankembedNearestNeighborsFeatures",
            description="Rankembed similarity features for a candidate nearest neighbor rankembed query.",
        ),
    ] = None
    """
    Rankembed similarity features for a candidate nearest neighbor rankembed query.
    """

    saft_entity_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchSaftEntityInfo],
        FieldMetadata(alias="saftEntityInfo"),
        pydantic.Field(
            alias="saftEntityInfo", description="The information about the saft entity annotation for this topic."
        ),
    ] = None
    """
    The information about the saft entity annotation for this topic.
    """

    topic_dense_vector: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="topicDenseVector"),
        pydantic.Field(
            alias="topicDenseVector",
            description="Raw float feature vector of the topic's co-text embedding representation in the Starburst space.",
        ),
    ] = None
    """
    Raw float feature vector of the topic's co-text embedding representation in the Starburst space.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
