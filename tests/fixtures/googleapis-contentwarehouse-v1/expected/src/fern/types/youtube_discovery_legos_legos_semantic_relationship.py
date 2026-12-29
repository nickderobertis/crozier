

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .youtube_discovery_legos_legos_semantic_relationship_context import (
    YoutubeDiscoveryLegosLegosSemanticRelationshipContext,
)


class YoutubeDiscoveryLegosLegosSemanticRelationship(UniversalBaseModel):
    """
    Description of a semantic Legos annotation. http://go/legos/project.md#semantic-intent-annotations
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence score. Thresholding at the confidence score at 0.XX yields annotations of precision of at least XX%. Only filled in the intent definition Legos. Please use IsSemanticAnnotationAtConfidenceThreshold() from video/youtube/discovery/legos/annotations/public/legos_annotations_util.h to obtain only intent definition Legos. For more information on the migration please look at go/legos-intent-migration.
    """

    contexts: typing.Optional[typing.List[YoutubeDiscoveryLegosLegosSemanticRelationshipContext]] = None
    topicality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="topicalityScore"),
        pydantic.Field(
            alias="topicalityScore",
            description="DEPRECATED. Please use confidence instead. Will be set to the same value as confidence in early January 2019. See go/legos-intent-migration for more information.",
        ),
    ] = None
    """
    DEPRECATED. Please use confidence instead. Will be set to the same value as confidence in early January 2019. See go/legos-intent-migration for more information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
