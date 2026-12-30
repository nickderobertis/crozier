

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_entity_annotations import VideoContentSearchEntityAnnotations


class VideoContentSearchVideoGeneratedQueryFeatures(UniversalBaseModel):
    """
    Contains video level features for generated queries that are applied at the video level.
    """

    filter_reason: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="filterReason"),
        pydantic.Field(
            alias="filterReason",
            description="A description of why the video was removed. This is intended for debugging generated queries that are filtered at the video level.",
        ),
    ] = None
    """
    A description of why the video was removed. This is intended for debugging generated queries that are filtered at the video level.
    """

    prefiltered_passage_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="prefilteredPassageCount"),
        pydantic.Field(
            alias="prefilteredPassageCount",
            description="The total number of passages that were input to generating queries for this video. This count might be bigger than the total number of anchors in the video as some of the anchors might have been filtered by the pipeline.",
        ),
    ] = None
    """
    The total number of passages that were input to generating queries for this video. This count might be bigger than the total number of anchors in the video as some of the anchors might have been filtered by the pipeline.
    """

    title_entity_annotations: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchEntityAnnotations],
        FieldMetadata(alias="titleEntityAnnotations"),
        pydantic.Field(
            alias="titleEntityAnnotations",
            description="Entity annotations for one of the mids representing the video title. This entity is either one of the blocklisted entities if at least of the mentioned entities in the title belongs to the blocklisted categories, or is the highest confidence entity for the title.",
        ),
    ] = None
    """
    Entity annotations for one of the mids representing the video title. This entity is either one of the blocklisted entities if at least of the mentioned entities in the title belongs to the blocklisted categories, or is the highest confidence entity for the title.
    """

    total_restricted_queries: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalRestrictedQueries"),
        pydantic.Field(
            alias="totalRestrictedQueries",
            description="The total number of queries that belong to the blocklisted categories for this video.",
        ),
    ] = None
    """
    The total number of queries that belong to the blocklisted categories for this video.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
