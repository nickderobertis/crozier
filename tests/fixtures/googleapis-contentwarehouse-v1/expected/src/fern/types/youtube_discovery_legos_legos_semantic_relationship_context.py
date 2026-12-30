

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .youtube_discovery_legos_legos_entity import YoutubeDiscoveryLegosLegosEntity
from .youtube_discovery_legos_legos_semantic_relationship_context_type import (
    YoutubeDiscoveryLegosLegosSemanticRelationshipContextType,
)


class YoutubeDiscoveryLegosLegosSemanticRelationshipContext(UniversalBaseModel):
    """
    Extra context about how the entity relates to the document. Typically vertical-specific.
    """

    subject: typing.Optional[YoutubeDiscoveryLegosLegosEntity] = pydantic.Field(default=None)
    """
    The subject of the semantic relationship. This is set when the relationship is derived from some other entity. The exact meaning of this field depends on the ContextType.
    """

    type: typing.Optional[YoutubeDiscoveryLegosLegosSemanticRelationshipContextType] = pydantic.Field(default=None)
    """
    The type of semantic relationship between the document and the entity. This allows one to retrieve vertical-specific fine-grained information about the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
