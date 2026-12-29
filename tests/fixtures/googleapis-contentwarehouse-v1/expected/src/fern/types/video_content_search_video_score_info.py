

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .classifier_porn_query_multi_label_classifier_output import ClassifierPornQueryMultiLabelClassifierOutput
from .video_content_search_ocr_video_feature import VideoContentSearchOcrVideoFeature
from .video_content_search_video_common_features import VideoContentSearchVideoCommonFeatures
from .video_content_search_video_generated_query_features import VideoContentSearchVideoGeneratedQueryFeatures
from .video_content_search_video_multimodal_topic_features import VideoContentSearchVideoMultimodalTopicFeatures


class VideoContentSearchVideoScoreInfo(UniversalBaseModel):
    """
    Video level scoring info.
    """

    common_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoCommonFeatures],
        FieldMetadata(alias="commonFeatures"),
        pydantic.Field(alias="commonFeatures", description="Anchor scoring features that apply to all anchor types."),
    ] = None
    """
    Anchor scoring features that apply to all anchor types.
    """

    ocr_video_feature: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchOcrVideoFeature],
        FieldMetadata(alias="ocrVideoFeature"),
        pydantic.Field(alias="ocrVideoFeature", description="OCR specific video level feature."),
    ] = None
    """
    OCR specific video level feature.
    """

    safe_search_classifier_output: typing_extensions.Annotated[
        typing.Optional[ClassifierPornQueryMultiLabelClassifierOutput],
        FieldMetadata(alias="safeSearchClassifierOutput"),
        pydantic.Field(
            alias="safeSearchClassifierOutput",
            description="The output of Safe Search's MultiLabelClassifier for video title.",
        ),
    ] = None
    """
    The output of Safe Search's MultiLabelClassifier for video title.
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The version of this VideoAnchorSets in spanner.
    """

    video_generated_query_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoGeneratedQueryFeatures],
        FieldMetadata(alias="videoGeneratedQueryFeatures"),
        pydantic.Field(
            alias="videoGeneratedQueryFeatures",
            description="Video-level features that apply to all the generated queries within this VideoAnchorSets.",
        ),
    ] = None
    """
    Video-level features that apply to all the generated queries within this VideoAnchorSets.
    """

    video_multimodal_topic_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoMultimodalTopicFeatures],
        FieldMetadata(alias="videoMultimodalTopicFeatures"),
        pydantic.Field(alias="videoMultimodalTopicFeatures", description="Video-level features for Multimodal topics."),
    ] = None
    """
    Video-level features for Multimodal topics.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchVideoScoreInfo)
