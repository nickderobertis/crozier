

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .classifier_porn_query_multi_label_classifier_output import ClassifierPornQueryMultiLabelClassifierOutput
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .video_content_search_anchor_common_feature_set import VideoContentSearchAnchorCommonFeatureSet
from .video_content_search_anchor_thumbnail_info import VideoContentSearchAnchorThumbnailInfo
from .video_content_search_caption_entity_anchor_features import VideoContentSearchCaptionEntityAnchorFeatures
from .video_content_search_caption_span_anchor_features import VideoContentSearchCaptionSpanAnchorFeatures
from .video_content_search_description_anchor_features import VideoContentSearchDescriptionAnchorFeatures
from .video_content_search_generative_prediction_features import VideoContentSearchGenerativePredictionFeatures
from .video_content_search_instruction_anchor_features import VideoContentSearchInstructionAnchorFeatures
from .video_content_search_instruction_training_data_anchor_features import (
    VideoContentSearchInstructionTrainingDataAnchorFeatures,
)
from .video_content_search_list_anchor_features import VideoContentSearchListAnchorFeatures
from .video_content_search_list_training_data_anchor_features import VideoContentSearchListTrainingDataAnchorFeatures
from .video_content_search_multimodal_topic_features import VideoContentSearchMultimodalTopicFeatures
from .video_content_search_multimodal_topic_training_features import VideoContentSearchMultimodalTopicTrainingFeatures
from .video_content_search_ocr_description_training_data_anchor_features import (
    VideoContentSearchOcrDescriptionTrainingDataAnchorFeatures,
)
from .video_content_search_on_screen_text_feature import VideoContentSearchOnScreenTextFeature
from .video_content_search_qna_anchor_features import VideoContentSearchQnaAnchorFeatures
from .video_content_search_shopping_opinions_anchor_features import VideoContentSearchShoppingOpinionsAnchorFeatures
from .video_content_search_text_similarity_features import VideoContentSearchTextSimilarityFeatures
from .video_content_search_video_anchor_rating_score import VideoContentSearchVideoAnchorRatingScore
from .video_content_search_video_anchor_score_info_label_transformation import (
    VideoContentSearchVideoAnchorScoreInfoLabelTransformation,
)


class VideoContentSearchVideoAnchorScoreInfo(UniversalBaseModel):
    """
    Message to contain scoring / debugging information. If you want to add information which is not directly used in the final VideoAnchor data, it should be put here. Next ID: 27
    """

    anchor_common_feature_set: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchAnchorCommonFeatureSet],
        FieldMetadata(alias="anchorCommonFeatureSet"),
        pydantic.Field(alias="anchorCommonFeatureSet", description="Common features for any anchor types."),
    ] = None
    """
    Common features for any anchor types.
    """

    attachments: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Additional attachments which extend MessageSet.
    """

    babel_checkpoint_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="babelCheckpointPath"),
        pydantic.Field(alias="babelCheckpointPath", description="The path to the particular babel checkpoint"),
    ] = None
    """
    The path to the particular babel checkpoint
    """

    caption_entity_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchCaptionEntityAnchorFeatures],
        FieldMetadata(alias="captionEntityAnchorFeatures"),
        pydantic.Field(
            alias="captionEntityAnchorFeatures",
            description="Training features and debug info for caption entity anchors.",
        ),
    ] = None
    """
    Training features and debug info for caption entity anchors.
    """

    caption_span_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchCaptionSpanAnchorFeatures],
        FieldMetadata(alias="captionSpanAnchorFeatures"),
        pydantic.Field(
            alias="captionSpanAnchorFeatures", description="Features for caption span anchors for use in training."
        ),
    ] = None
    """
    Features for caption span anchors for use in training.
    """

    description_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchDescriptionAnchorFeatures],
        FieldMetadata(alias="descriptionAnchorFeatures"),
        pydantic.Field(
            alias="descriptionAnchorFeatures", description="Description anchor features for use in training."
        ),
    ] = None
    """
    Description anchor features for use in training.
    """

    filter_reason: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="filterReason"),
        pydantic.Field(
            alias="filterReason",
            description="A description of why the anchor was removed. This is intended for debugging anchor sets which use multiple heuristics to filter anchors.",
        ),
    ] = None
    """
    A description of why the anchor was removed. This is intended for debugging anchor sets which use multiple heuristics to filter anchors.
    """

    filtered: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the anchor will be removed in the final proto.
    """

    generative_features: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchGenerativePredictionFeatures]],
        FieldMetadata(alias="generativeFeatures"),
        pydantic.Field(alias="generativeFeatures", description="Generated predictions from generative models"),
    ] = None
    """
    Generated predictions from generative models
    """

    instruction_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchInstructionAnchorFeatures],
        FieldMetadata(alias="instructionAnchorFeatures"),
        pydantic.Field(alias="instructionAnchorFeatures", description="Anchor level features for Instruction anchors."),
    ] = None
    """
    Anchor level features for Instruction anchors.
    """

    instruction_training_data_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchInstructionTrainingDataAnchorFeatures],
        FieldMetadata(alias="instructionTrainingDataAnchorFeatures"),
        pydantic.Field(
            alias="instructionTrainingDataAnchorFeatures", description="Training data features for Instruction anchors."
        ),
    ] = None
    """
    Training data features for Instruction anchors.
    """

    label_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="labelLanguage"),
        pydantic.Field(alias="labelLanguage", description="Detected language of label"),
    ] = None
    """
    Detected language of label
    """

    label_transformation: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchVideoAnchorScoreInfoLabelTransformation]],
        FieldMetadata(alias="labelTransformation"),
        pydantic.Field(alias="labelTransformation"),
    ] = None
    list_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchListAnchorFeatures],
        FieldMetadata(alias="listAnchorFeatures"),
        pydantic.Field(alias="listAnchorFeatures", description="List anchor features."),
    ] = None
    """
    List anchor features.
    """

    list_training_data_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchListTrainingDataAnchorFeatures],
        FieldMetadata(alias="listTrainingDataAnchorFeatures"),
        pydantic.Field(
            alias="listTrainingDataAnchorFeatures",
            description="Anchor level metadata about the description anchors used to build training data for list anchors.",
        ),
    ] = None
    """
    Anchor level metadata about the description anchors used to build training data for list anchors.
    """

    multimodal_topic_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMultimodalTopicFeatures],
        FieldMetadata(alias="multimodalTopicFeatures"),
        pydantic.Field(alias="multimodalTopicFeatures", description="Multimodal features for a generated topic."),
    ] = None
    """
    Multimodal features for a generated topic.
    """

    multimodal_topic_training_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchMultimodalTopicTrainingFeatures],
        FieldMetadata(alias="multimodalTopicTrainingFeatures"),
        pydantic.Field(
            alias="multimodalTopicTrainingFeatures",
            description="Features for a generated topic used to build training data for multimodal topics.",
        ),
    ] = None
    """
    Features for a generated topic used to build training data for multimodal topics.
    """

    normalized_babel_embedding: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="normalizedBabelEmbedding"),
        pydantic.Field(
            alias="normalizedBabelEmbedding",
            description="Normalized babel embedding of anchor.label(). If the label has more than one sentences, the embedding will be the averaged normalized embedding of each sentence.",
        ),
    ] = None
    """
    Normalized babel embedding of anchor.label(). If the label has more than one sentences, the embedding will be the averaged normalized embedding of each sentence.
    """

    ocr_anchor_feature: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchOnScreenTextFeature],
        FieldMetadata(alias="ocrAnchorFeature"),
        pydantic.Field(alias="ocrAnchorFeature", description="OCR anchor features."),
    ] = None
    """
    OCR anchor features.
    """

    ocr_description_training_data_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchOcrDescriptionTrainingDataAnchorFeatures],
        FieldMetadata(alias="ocrDescriptionTrainingDataAnchorFeatures"),
        pydantic.Field(
            alias="ocrDescriptionTrainingDataAnchorFeatures",
            description="Anchor level metadata about the join of description anchors and OCR data which is used to build training data.",
        ),
    ] = None
    """
    Anchor level metadata about the join of description anchors and OCR data which is used to build training data.
    """

    opinions_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchShoppingOpinionsAnchorFeatures],
        FieldMetadata(alias="opinionsAnchorFeatures"),
        pydantic.Field(alias="opinionsAnchorFeatures", description="Shopping Opinions anchor features."),
    ] = None
    """
    Shopping Opinions anchor features.
    """

    qna_anchor_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchQnaAnchorFeatures],
        FieldMetadata(alias="qnaAnchorFeatures"),
        pydantic.Field(alias="qnaAnchorFeatures", description="Q&A anchor features for use in training."),
    ] = None
    """
    Q&A anchor features for use in training.
    """

    rating_score: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoAnchorRatingScore],
        FieldMetadata(alias="ratingScore"),
        pydantic.Field(alias="ratingScore", description="Human rating score, used for training."),
    ] = None
    """
    Human rating score, used for training.
    """

    safe_search_classifier_output: typing_extensions.Annotated[
        typing.Optional[ClassifierPornQueryMultiLabelClassifierOutput],
        FieldMetadata(alias="safeSearchClassifierOutput"),
        pydantic.Field(
            alias="safeSearchClassifierOutput", description="The output of Safe Search's MultiLabelClassifier."
        ),
    ] = None
    """
    The output of Safe Search's MultiLabelClassifier.
    """

    text_similarity_features: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchTextSimilarityFeatures]],
        FieldMetadata(alias="textSimilarityFeatures"),
        pydantic.Field(alias="textSimilarityFeatures", description="ASR matching feature for any anchor types."),
    ] = None
    """
    ASR matching feature for any anchor types.
    """

    thumbnail_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchAnchorThumbnailInfo],
        FieldMetadata(alias="thumbnailInfo"),
        pydantic.Field(alias="thumbnailInfo", description="Information about the thumbnail anchor."),
    ] = None
    """
    Information about the thumbnail anchor.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchVideoAnchorScoreInfo)
