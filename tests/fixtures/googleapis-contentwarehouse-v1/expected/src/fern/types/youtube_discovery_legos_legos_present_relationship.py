

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .youtube_discovery_legos_legos_semantic_relationship_context import (
    YoutubeDiscoveryLegosLegosSemanticRelationshipContext,
)


class YoutubeDiscoveryLegosLegosPresentRelationship(UniversalBaseModel):
    """
    Description of a present Legos annotation.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence score. Thresholding at the confidence score at 0.XX yields annotations of precision of at least XX%.
    """

    contexts: typing.Optional[typing.List[YoutubeDiscoveryLegosLegosSemanticRelationshipContext]] = pydantic.Field(
        default=None
    )
    """
    Extra context about how the entity relates to the document. Typically vertical-specific. Please refrain from populating this field as we're working on migrating most of the use cases to the LegosEntity proto so clients don't have to scan all relationships to know which annotations they may be interested in.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
