

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .youtube_discovery_legos_legos_entity import YoutubeDiscoveryLegosLegosEntity
from .youtube_discovery_legos_legos_format_relationship import YoutubeDiscoveryLegosLegosFormatRelationship
from .youtube_discovery_legos_legos_present_relationship import YoutubeDiscoveryLegosLegosPresentRelationship
from .youtube_discovery_legos_legos_semantic_relationship import YoutubeDiscoveryLegosLegosSemanticRelationship
from .youtube_discovery_legos_legos_taxonomic_relationship import YoutubeDiscoveryLegosLegosTaxonomicRelationship


class YoutubeDiscoveryLegosLegosAnnotation(UniversalBaseModel):
    """
    The annotation of a document by a given entity, for a given type of relationship.
    """

    entity: typing.Optional[YoutubeDiscoveryLegosLegosEntity] = pydantic.Field(default=None)
    """
    The entity annotating the document.
    """

    format: typing.Optional[YoutubeDiscoveryLegosLegosFormatRelationship] = pydantic.Field(default=None)
    """
    The annotation is a format annotation, i.e. it tells the format of the video.
    """

    present: typing.Optional[YoutubeDiscoveryLegosLegosPresentRelationship] = pydantic.Field(default=None)
    """
    The annotation is present in the video. Semantic Legos and Presence Legos naturally overlap and can contain the same entities. However, we do not enforce a strict subset relation.
    """

    semantic: typing.Optional[YoutubeDiscoveryLegosLegosSemanticRelationship] = pydantic.Field(default=None)
    """
    The annotation is a semantic annotation, i.e. it tells what the document is about and what the reasons to watch the video are. The annotation should be valid for the complete annotated document, not simply a part of the document such as a video segment.
    """

    taxonomic: typing.Optional[YoutubeDiscoveryLegosLegosTaxonomicRelationship] = pydantic.Field(default=None)
    """
    The annotation is a taxonomic annotation, i.e. it tells to which class of the Legos taxonomy the document belongs to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
