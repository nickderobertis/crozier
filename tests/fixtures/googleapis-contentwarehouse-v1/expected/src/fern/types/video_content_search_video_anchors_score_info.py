

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .video_content_search_anchors_common_feature_set import VideoContentSearchAnchorsCommonFeatureSet
from .video_content_search_caption_entity_anchor_set_features import VideoContentSearchCaptionEntityAnchorSetFeatures
from .video_content_search_caption_span_anchor_set_features import VideoContentSearchCaptionSpanAnchorSetFeatures
from .video_content_search_comment_anchor_set_features import VideoContentSearchCommentAnchorSetFeatures
from .video_content_search_description_anchor_set_features import VideoContentSearchDescriptionAnchorSetFeatures
from .video_content_search_list_anchor_set_features import VideoContentSearchListAnchorSetFeatures
from .video_content_search_list_training_data_set_features import VideoContentSearchListTrainingDataSetFeatures
from .video_content_search_ocr_description_training_data_set_features import (
    VideoContentSearchOcrDescriptionTrainingDataSetFeatures,
)
from .video_content_search_on_screen_text_cluster_feature import VideoContentSearchOnScreenTextClusterFeature
from .video_content_search_qna_anchor_set_features import VideoContentSearchQnaAnchorSetFeatures
from .video_content_search_sports_key_moments_anchor_set_features import (
    VideoContentSearchSportsKeyMomentsAnchorSetFeatures,
)
from .video_content_search_video_anchor_set_rating_score import VideoContentSearchVideoAnchorSetRatingScore


class VideoContentSearchVideoAnchorsScoreInfo(UniversalBaseModel):
    """
    Message to contain scoring / debugging information. If you want to add information which is not directly used in the final VideoAnchors data, it should be put here. Next ID: 14
    """

    anchors_common_feature_set: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchAnchorsCommonFeatureSet],
        FieldMetadata(alias="anchorsCommonFeatureSet"),
        pydantic.Field(alias="anchorsCommonFeatureSet", description="Common set-level features for any anchor types."),
    ] = None
    """
    Common set-level features for any anchor types.
    """

    caption_entity_anchor_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchCaptionEntityAnchorSetFeatures],
        FieldMetadata(alias="captionEntityAnchorSetFeatures"),
        pydantic.Field(
            alias="captionEntityAnchorSetFeatures",
            description="Training features and debug info for caption entity anchors.",
        ),
    ] = None
    """
    Training features and debug info for caption entity anchors.
    """

    caption_span_anchor_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchCaptionSpanAnchorSetFeatures],
        FieldMetadata(alias="captionSpanAnchorSetFeatures"),
        pydantic.Field(alias="captionSpanAnchorSetFeatures"),
    ] = None
    comment_anchor_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchCommentAnchorSetFeatures],
        FieldMetadata(alias="commentAnchorSetFeatures"),
        pydantic.Field(alias="commentAnchorSetFeatures", description="Set-level features for comment anchors."),
    ] = None
    """
    Set-level features for comment anchors.
    """

    description_anchor_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchDescriptionAnchorSetFeatures],
        FieldMetadata(alias="descriptionAnchorSetFeatures"),
        pydantic.Field(
            alias="descriptionAnchorSetFeatures", description="Description anchor features for use in training."
        ),
    ] = None
    """
    Description anchor features for use in training.
    """

    filtered: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the anchors will be removed in the final proto.
    """

    list_anchor_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchListAnchorSetFeatures],
        FieldMetadata(alias="listAnchorSetFeatures"),
        pydantic.Field(alias="listAnchorSetFeatures", description="Set-level features for list anchors."),
    ] = None
    """
    Set-level features for list anchors.
    """

    list_training_data_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchListTrainingDataSetFeatures],
        FieldMetadata(alias="listTrainingDataSetFeatures"),
        pydantic.Field(
            alias="listTrainingDataSetFeatures",
            description="Set level metadata about the description anchors used to build training data for List Description anchors.",
        ),
    ] = None
    """
    Set level metadata about the description anchors used to build training data for List Description anchors.
    """

    ocr_anchor_cluster_feature: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchOnScreenTextClusterFeature],
        FieldMetadata(alias="ocrAnchorClusterFeature"),
        pydantic.Field(alias="ocrAnchorClusterFeature", description="OCR anchor cluster features."),
    ] = None
    """
    OCR anchor cluster features.
    """

    ocr_description_training_data_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchOcrDescriptionTrainingDataSetFeatures],
        FieldMetadata(alias="ocrDescriptionTrainingDataSetFeatures"),
        pydantic.Field(
            alias="ocrDescriptionTrainingDataSetFeatures",
            description="Set level metadata about the join of description anchors and OCR data which is used to build training data.",
        ),
    ] = None
    """
    Set level metadata about the join of description anchors and OCR data which is used to build training data.
    """

    qna_anchor_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchQnaAnchorSetFeatures],
        FieldMetadata(alias="qnaAnchorSetFeatures"),
        pydantic.Field(alias="qnaAnchorSetFeatures", description="Metadata such as model versions for Q&A anchors."),
    ] = None
    """
    Metadata such as model versions for Q&A anchors.
    """

    rating_score: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoAnchorSetRatingScore],
        FieldMetadata(alias="ratingScore"),
        pydantic.Field(alias="ratingScore", description="Human rating score, used for training."),
    ] = None
    """
    Human rating score, used for training.
    """

    sports_key_moments_anchor_set_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchSportsKeyMomentsAnchorSetFeatures],
        FieldMetadata(alias="sportsKeyMomentsAnchorSetFeatures"),
        pydantic.Field(alias="sportsKeyMomentsAnchorSetFeatures"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchVideoAnchorsScoreInfo)
