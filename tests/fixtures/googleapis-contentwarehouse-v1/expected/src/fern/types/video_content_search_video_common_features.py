

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .video_content_search_caption_info import VideoContentSearchCaptionInfo


class VideoContentSearchVideoCommonFeatures(UniversalBaseModel):
    """
    Contains video level features that apply to all anchor types.
    """

    anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorCount"),
        pydantic.Field(alias="anchorCount", description="The total number of anchors in all video anchor sets."),
    ] = None
    """
    The total number of anchors in all video anchor sets.
    """

    caption_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchCaptionInfo],
        FieldMetadata(alias="captionInfo"),
        pydantic.Field(
            alias="captionInfo",
            description="The caption data for the video transcript. The models used for unified scorer. Should be a filepath that contains saved_model.pb and a variables/ folder",
        ),
    ] = None
    """
    The caption data for the video transcript. The models used for unified scorer. Should be a filepath that contains saved_model.pb and a variables/ folder
    """

    label_phrase_embedding_model: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="labelPhraseEmbeddingModel"),
        pydantic.Field(
            alias="labelPhraseEmbeddingModel", description="The model used for generating label_phrase_embedding."
        ),
    ] = None
    """
    The model used for generating label_phrase_embedding.
    """

    unified_scoring_bert_models: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="unifiedScoringBertModels"),
        pydantic.Field(alias="unifiedScoringBertModels"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchVideoCommonFeatures)
